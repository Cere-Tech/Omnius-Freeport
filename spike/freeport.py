#!/usr/bin/env python3
"""Omnius Freeport — Phase 0 spike.

Proves the two riskiest loops:
  A) Peer distribution: a game build is split into hashed, encrypted,
     content-addressed chunks; a peer fetches only the chunks it lacks
     (resume + delta updates fall out of content addressing), verifies
     every chunk against the manifest, and reassembles the build.
  B) Credit receipts: every verified chunk served mints credits in an
     append-only, hash-chained, source-tagged ledger.

Stdlib only. NOTE: chunk encryption here is an HMAC-SHA256 keystream
construction for the spike; production must use a vetted AEAD cipher
(e.g. ChaCha20-Poly1305 via a maintained library) — see README.
"""
import argparse, hashlib, hmac, json, os, socket, socketserver, struct, sys, time
from pathlib import Path

CHUNK = 256 * 1024  # 256 KiB chunks for the spike

def sha256(b): return hashlib.sha256(b).hexdigest()

def keystream(key: bytes, nonce: bytes, n: int) -> bytes:
    out, counter = b"", 0
    while len(out) < n:
        out += hmac.new(key, nonce + struct.pack(">Q", counter), hashlib.sha256).digest()
        counter += 1
    return out[:n]

def crypt(key: bytes, chunk_id: str, data: bytes) -> bytes:
    ks = keystream(key, bytes.fromhex(chunk_id), len(data))
    return bytes(a ^ b for a, b in zip(data, ks))

# ---------- pack ----------
def pack(build_dir: Path, store: Path, key: bytes, name: str, version: str):
    store.mkdir(parents=True, exist_ok=True)
    files, chunks = [], {}
    for path in sorted(p for p in build_dir.rglob("*") if p.is_file()):
        rel = str(path.relative_to(build_dir))
        data = path.read_bytes()
        ids = []
        for i in range(0, len(data), CHUNK) or [0]:
            piece = data[i:i + CHUNK]
            cid = sha256(piece)
            ids.append(cid)
            if cid not in chunks:
                chunks[cid] = len(piece)
                blob = store / cid
                if not blob.exists():
                    blob.write_bytes(crypt(key, cid, piece))
        files.append({"path": rel, "size": len(data), "chunks": ids})
    manifest = {"name": name, "version": version, "chunk_size": CHUNK,
                "files": files, "chunks": chunks,
                "total_bytes": sum(f["size"] for f in files)}
    manifest["manifest_id"] = sha256(json.dumps(
        {k: manifest[k] for k in ("name", "version", "files")},
        sort_keys=True).encode())
    (store / "manifest.json").write_text(json.dumps(manifest, indent=2))
    return manifest

# ---------- ledger ----------
class Ledger:
    """Append-only, hash-chained, source-tagged credit ledger."""
    def __init__(self, path: Path):
        self.path = path
        self.prev = "0" * 64
        if path.exists() and path.stat().st_size:
            self.prev = json.loads(path.read_text().splitlines()[-1])["entry_hash"]
    def mint(self, account: str, credits: float, source: dict):
        entry = {"ts": time.time(), "account": account, "credits": credits,
                 "source": source, "prev": self.prev}
        entry["entry_hash"] = sha256(json.dumps(entry, sort_keys=True).encode())
        with self.path.open("a") as f:
            f.write(json.dumps(entry) + "\n")
        self.prev = entry["entry_hash"]
        return entry
    @staticmethod
    def verify(path: Path):
        prev, balances = "0" * 64, {}
        for line in path.read_text().splitlines():
            e = json.loads(line)
            assert e["prev"] == prev, "ledger chain broken"
            h = e.pop("entry_hash")
            assert sha256(json.dumps(e, sort_keys=True).encode()) == h, "entry tampered"
            prev = h
            balances[e["account"]] = balances.get(e["account"], 0) + e["credits"]
        return balances

# ---------- peer protocol ----------
# Messages: 1-byte type + 4-byte length + payload.
# 'M' manifest request -> 'm' manifest json
# 'C' chunk request (hex id) -> 'c' encrypted chunk | '!' not found
# 'R' receipt (json: seeder, chunk, bytes) -> 'r' ack   [downloader attests]
def send(sock, kind: bytes, payload: bytes = b""):
    sock.sendall(kind + struct.pack(">I", len(payload)) + payload)

def recv(sock):
    head = b""
    while len(head) < 5:
        part = sock.recv(5 - len(head))
        if not part: raise ConnectionError("peer closed")
        head += part
    kind, n = head[:1], struct.unpack(">I", head[1:])[0]
    data = b""
    while len(data) < n:
        part = sock.recv(min(1 << 20, n - len(data)))
        if not part: raise ConnectionError("peer closed mid-message")
        data += part
    return kind, data

RATE_CREDITS_PER_GB = 50.0  # illustrative spike rate; real rates float (Appendix C)

def make_handler(store: Path, ledger: Ledger, seeder: str):
    class Handler(socketserver.BaseRequestHandler):
        def handle(self):
            while True:
                try: kind, payload = recv(self.request)
                except ConnectionError: return
                if kind == b"M":
                    send(self.request, b"m", (store / "manifest.json").read_bytes())
                elif kind == b"C":
                    blob = store / payload.decode()
                    if blob.exists(): send(self.request, b"c", blob.read_bytes())
                    else: send(self.request, b"!")
                elif kind == b"R":
                    r = json.loads(payload)
                    credits = r["bytes"] / 1e9 * RATE_CREDITS_PER_GB
                    ledger.mint(seeder, round(credits, 6),
                                {"kind": "seeding", "chunk": r["chunk"],
                                 "bytes": r["bytes"], "manifest": r["manifest"]})
                    send(self.request, b"r")
    return Handler

def serve(store: Path, ledger_path: Path, seeder: str, port: int):
    ledger = Ledger(ledger_path)
    with socketserver.ThreadingTCPServer(("127.0.0.1", port),
                                         make_handler(store, ledger, seeder)) as srv:
        srv.allow_reuse_address = True
        print(f"seeding {store} as {seeder} on 127.0.0.1:{port}", flush=True)
        srv.serve_forever()

def fetch(host: str, port: int, store: Path, key: bytes):
    """Fetch manifest + missing chunks; verify each; attest receipts."""
    store.mkdir(parents=True, exist_ok=True)
    with socket.create_connection((host, port)) as sock:
        send(sock, b"M"); kind, payload = recv(sock)
        manifest = json.loads(payload)
        (store / "manifest.json").write_bytes(payload)
        wanted = [cid for cid in manifest["chunks"]
                  if not (store / cid).exists()
                  or sha256(crypt(key, cid, (store / cid).read_bytes())) != cid]
        fetched = 0
        for cid in wanted:
            send(sock, b"C", cid.encode()); kind, blob = recv(sock)
            assert kind == b"c", f"peer lacks chunk {cid}"
            plain = crypt(key, cid, blob)
            assert sha256(plain) == cid, f"chunk {cid} failed verification"
            (store / cid).write_bytes(blob)
            fetched += len(plain)
            send(sock, b"R", json.dumps(
                {"chunk": cid, "bytes": len(plain),
                 "manifest": manifest["manifest_id"]}).encode())
            recv(sock)
        return manifest, len(wanted), fetched

def install(store: Path, out: Path, key: bytes):
    manifest = json.loads((store / "manifest.json").read_text())
    for f in manifest["files"]:
        dest = out / f["path"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        data = b"".join(crypt(key, cid, (store / cid).read_bytes())
                        for cid in f["chunks"])
        assert len(data) == f["size"]
        dest.write_bytes(data)
    return manifest

def main():
    ap = argparse.ArgumentParser(description="Omnius Freeport Phase 0 spike")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, args in [("pack", ["build", "store"]), ("serve", ["store"]),
                       ("fetch", ["store"]), ("install", ["store", "out"])]:
        p = sub.add_parser(name)
        for a in args: p.add_argument(a)
        p.add_argument("--key", default="freeport-spike-key")
        p.add_argument("--port", type=int, default=47777)
        p.add_argument("--name", default="demo-game")
        p.add_argument("--version", default="1.0")
        p.add_argument("--seeder", default="seeder-1")
        p.add_argument("--ledger", default="ledger.jsonl")
    a = ap.parse_args()
    key = sha256(a.key.encode()).encode()
    if a.cmd == "pack":
        m = pack(Path(a.build), Path(a.store), key, a.name, a.version)
        print(f"packed {m['name']} {m['version']}: {len(m['files'])} files, "
              f"{len(m['chunks'])} chunks, {m['total_bytes']} bytes, "
              f"manifest {m['manifest_id'][:12]}")
    elif a.cmd == "serve":
        serve(Path(a.store), Path(a.ledger), a.seeder, a.port)
    elif a.cmd == "fetch":
        m, n, fetched = fetch("127.0.0.1", a.port, Path(a.store), key)
        print(f"fetched {n} chunks ({fetched} bytes) of {m['name']} {m['version']}; "
              f"{len(m['chunks']) - n} already present")
    elif a.cmd == "install":
        m = install(Path(a.store), Path(a.out), key)
        print(f"installed {m['name']} {m['version']} to {a.out}")

if __name__ == "__main__":
    main()
