"""Make the X5's bundle for the web patcher (in Amoleo-OS, here as hub/).

    python tools/build_x5.py <devkitPro>    (makes work/x5)
    python tools/make_bundle.py             (makes work/x5-bundle.zip)
"""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(root / 'tools'), str(root / 'hub/tools')]
import bundle
import x5_patch

work = root / 'work/x5'
stub, front = (work / 'stub.bin').read_bytes(), (work / 'FRONTEND.BIN').read_bytes()
cart = {'input': {'name': 'GBAOS.GBA', 'sha256': x5_patch.STOCK_SHA256},
        'path': 'GBASYS/GBAOS.GBA', 'runs': bundle.encoded(x5_patch.runs(stub)),
        'files': [{'url': 'FRONTEND.BIN', 'path': 'GBASYS/SLOT/FRONTEND.BIN', 'sha256': bundle.sha(front)}]}
bundle.write(root / 'work/x5-bundle.zip', 'x5', cart, {'FRONTEND.BIN': front}, root,
             'https://github.com/ValadAmoleo/Amoleo-OS-GBA', ['common', 'platform', 'kernels/omega-de/source', 'tools', 'hub'])
