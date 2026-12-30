"""Locks a private JSON file so only Keegan's unlock code can open it.
  python3 tools/lock.py <private.json> data/<name>.lock.json
Uses the PUBLIC key in keys/pub.pem, so locking needs no secret. Nothing here can unlock. Never commit the private input file."""
import sys, os, json, base64, gzip
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
b = lambda x: base64.b64encode(x).decode(); here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(sys.argv[1])); pub = serialization.load_pem_public_key(open(here + "/../keys/pub.pem", "rb").read())
k, iv = os.urandom(32), os.urandom(12)
ct = AESGCM(k).encrypt(iv, gzip.compress(json.dumps(d, ensure_ascii=False).encode()), None)
json.dump({"v": 1, "k": b(pub.encrypt(k, padding.OAEP(padding.MGF1(hashes.SHA256()), hashes.SHA256(), None))), "iv": b(iv), "ct": b(ct)}, open(sys.argv[2], "w"))
print("locked", sys.argv[2], len(ct), "bytes")
