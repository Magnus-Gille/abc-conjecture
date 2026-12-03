"""Replay the complete W_10=1 certificate for (1,8,9) with standard Python."""
from math import prod
from pathlib import Path
import json
import runpy
import subprocess
import sys

def main():
    here = Path(__file__).resolve().parent
    verify = runpy.run_path(str(here.parent / "pocklington_certificate.py"))["verify_bundle"]
    c, d = 9, -7
    layers = []
    for _ in range(10):
        layers.append(abs(d))
        c, d = c*c, c*c-2*d*d
    for path, target in [(here / "abc_fixed_seed_layers0_6.pocklington.json",prod(layers[:7])),
                         (here.parent / "quadratic-level7-pocklington.json",layers[7])]:
        bundle = json.loads(path.read_text())
        if not verify(bundle) or prod(map(int,bundle["roots"])) != target:
            raise ValueError(f"factor proof does not match the orbit: {path.name}")
    subprocess.run([sys.executable, here / "abc_fixed_seed_verify_layer8.py",
                    here / "abc_fixed_seed_layer8.pocklington.json"],check=True)
    subprocess.run([sys.executable, here / "abc_fixed_seed_verify_layer9.py",
                    here / "abc_fixed_seed_layer9.ecpp.json",
                    here / "abc_fixed_seed_layer9_leaves.pocklington.json"],check=True)
    print("All ten layers squarefree. W_10(1,8,9) = 1.")

if __name__ == "__main__":
    main()
