"""Check the CSS archive, then run the individual studies with the same Python."""
import hashlib
import json
import subprocess
import sys
from itertools import combinations
from math import dist
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUDIES = (
    ("stabilizer/13-6-3", "scripts/check.py"),
    ("css/20-8-4", "scripts/check.py"),
    ("css/20-8-4", "scripts/decoder.py"),
    ("css/22-10-4", "scripts/check.py"),
    ("css/22-10-4", "scripts/decoder.py"),
    ("css/24-12-4", "scripts/check.py"),
    ("css/24-12-4", "scripts/decoder.py"),
    ("css/26-14-4", "scripts/check.py"),
    ("css/26-14-4", "scripts/decoder.py"),
    ("css/28-16-4", "scripts/check.py"),
    ("css/28-16-4", "scripts/decoder.py"),
    ("css/32-20-4", "scripts/check.py"),
    ("css/32-20-4", "scripts/decoder.py"),
    ("css/33-21-3", "scripts/check.py"),
    ("css/33-21-3", "scripts/decoder.py"),
    ("css/34-22-3", "scripts/check.py"),
    ("css/34-22-3", "scripts/decoder.py"),
    ("css/35-23-3", "scripts/check.py"),
    ("css/35-23-3", "scripts/decoder.py"),
    ("css/36-24-3", "scripts/check.py"),
    ("css/36-24-3", "scripts/decoder.py"),
    ("css/37-25-3", "scripts/check.py"),
    ("css/37-25-3", "scripts/decoder.py"),
    ("css/38-26-3", "scripts/check.py"),
    ("css/38-26-3", "scripts/decoder.py"),
    ("css/39-27-3", "scripts/check.py"),
    ("css/39-27-3", "scripts/decoder.py"),
    ("css/40-28-3", "scripts/check.py"),
    ("css/40-28-3", "scripts/decoder.py"),
    ("css/41-29-3", "scripts/check.py"),
    ("css/41-29-3", "scripts/decoder.py"),
    ("css/42-30-3", "scripts/check.py"),
    ("css/42-30-3", "scripts/decoder.py"),
    ("css/43-31-3", "scripts/check.py"),
    ("css/43-31-3", "scripts/decoder.py"),
    ("css/44-32-3", "scripts/check.py"),
    ("css/44-32-3", "scripts/decoder.py"),
    ("css/45-33-3", "scripts/check.py"),
    ("css/45-33-3", "scripts/decoder.py"),
    ("css/46-34-3", "scripts/check.py"),
    ("css/46-34-3", "scripts/decoder.py"),
    ("css/47-35-3", "scripts/check.py"),
    ("css/47-35-3", "scripts/decoder.py"),
    ("css/48-36-3", "scripts/check.py"),
    ("css/48-36-3", "scripts/decoder.py"),
    ("css/49-37-3", "scripts/check.py"),
    ("css/49-37-3", "scripts/decoder.py"),
    ("css/50-38-3", "scripts/check.py"),
    ("css/50-38-3", "scripts/decoder.py"),
    ("css/51-39-3", "scripts/check.py"),
    ("css/51-39-3", "scripts/decoder.py"),
    ("css/52-40-3", "scripts/check.py"),
    ("css/52-40-3", "scripts/decoder.py"),
    ("css/53-41-3", "scripts/check.py"),
    ("css/53-41-3", "scripts/decoder.py"),
    ("css/54-42-3", "scripts/check.py"),
    ("css/54-42-3", "scripts/decoder.py"),
    ("css/55-43-3", "scripts/check.py"),
    ("css/55-43-3", "scripts/decoder.py"),
    ("css/56-44-3", "scripts/check.py"),
    ("css/56-44-3", "scripts/decoder.py"),
    ("css/57-45-3", "scripts/check.py"),
    ("css/57-45-3", "scripts/decoder.py"),
    ("css/17-7-3", "scripts/check_bounds.py"),
    ("css/17-7-3", "scripts/layout.py"),
    ("css/17-7-3", "scripts/decoder.py"),
    ("css/18-8-3", "scripts/check_bounds.py"),
    ("css/18-8-3", "scripts/layout.py"),
    ("css/18-8-3", "scripts/decoder.py"),
    ("css/19-9-3", "scripts/check.py"),
    ("css/19-9-3", "scripts/check_comparison.py"),
    ("css/19-9-3", "scripts/decoder.py"),
    ("css/20-10-3", "scripts/check.py"),
    ("css/20-10-3", "scripts/check_comparison.py"),
    ("css/20-10-3", "scripts/decoder.py"),
    ("css/21-11-3", "scripts/check.py"),
    ("css/21-11-3", "scripts/decoder.py"),
    ("css/22-12-3", "scripts/check.py"),
    ("css/22-12-3", "scripts/check_comparison.py"),
    ("css/22-12-3", "scripts/decoder.py"),
    ("css/23-13-3", "scripts/check.py"),
    ("css/24-14-3", "scripts/check.py"),
    ("css/24-14-3", "scripts/check_comparison.py"),
    ("css/25-15-3", "scripts/check.py"),
    ("css/26-16-3", "scripts/check.py"),
    ("css/26-16-3", "runs/compare.py"),
    ("css/27-17-3", "scripts/check.py"),
    ("css/28-18-3", "scripts/reproduce.py"),
    ("css/28-18-3", "layout/replay.py"),
    ("css/29-19-3", "scripts/check.py"),
    ("css/30-20-3", "scripts/check.py"),
)


def span(rows):
    sums = {0}
    for row in rows:
        sums |= {x ^ row for x in sums}
    return sums


def verify_css(path):
    doc = json.loads(path.read_bytes())
    n, k = doc["n"], doc["k"]
    rows = [doc["checks"][s] for s in "XZ"]
    assert all(len(part) == 5 for part in rows)
    assert n - k == 10
    for part in rows:
        for row in part:
            assert len(row) == len(set(row)) and all(0 <= i < n for i in row)
    x, z = [[sum(1 << i for i in row) for row in part] for part in rows]
    assert all((a & b).bit_count() % 2 == 0 for a in x for b in z)
    for side in (x, z):
        group = span(side)
        assert len(group) == 32 and min(a.bit_count() for a in group if a) > 4
    # With no low-weight stabilizer, any zero-syndrome triple is logical.
    # Distinct nonzero binary columns exclude weight one and two. Any
    # nonzero X or Z component of a commuting triple must fill its support.
    triples = []
    columns = []
    for side in (x, z):
        col = [sum(((row >> i) & 1) << j for j, row in enumerate(side))
               for i in range(n)]
        assert len(set(col)) == n and 0 not in col
        t = {(a, b, c) for a, b, c in combinations(range(n), 3)
             if col[a] ^ col[b] ^ col[c] == 0}
        assert t
        triples.append(t)
        columns.append(col)
    left, right = triples
    logical = len(left) + len(right) + len(left & right)
    errors = [(a, b << 5, a | (b << 5)) for a, b in zip(*columns)]
    syndromes = {0} | {e for site in errors for e in site}
    assert len(syndromes) == 1 + 3 * n
    syndromes.update(a ^ b for s, t in combinations(errors, 2) for a in s for b in t)
    sites = doc["locality"]["coordinates"]
    assert len(sites) == n and all(len(p) == 2 for p in sites)
    assert min(dist(a, b) for a, b in combinations(sites, 2)) >= 1 - 1e-10
    diameter = max(dist(sites[i], sites[j]) for row in rows[0] + rows[1]
                   for i, j in combinations(row, 2))
    assert diameter <= 4
    recorded = doc["locality"].get("interaction_radius", diameter)
    assert abs(recorded - diameter) < 1e-7
    w = max(map(len, rows[0] + rows[1]))
    assert w == n - 14
    print(f"{path.relative_to(ROOT).as_posix():44s} w={w} L3={logical} "
          f"B={len(syndromes):4d} r={diameter:.9f} g={36*k/n/diameter**4:.9f}",
          flush=True)
    return (n, tuple(x), tuple(z))


def verify_receipt():
    folder = ROOT / "css/27-17-3"
    evidence = folder / "evidence"
    source = (evidence / "submission.json").read_bytes()
    raw = (evidence / "official-receipt.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == (
        "652ac8c06db1b5e54d4aa8031e5c533f6b5ef40c29b6b18d25d7798ff2cf4296"
    )
    receipt = json.loads(raw)
    who = receipt["submission"]
    assert who["pull_request"] == 18371 and who["pr_author"] == "fykuang02"
    assert who["head_sha"] == "a74af9d113ca7aa6806aaf2c7636cfb127cae7e7"
    assert who["sha256"] == hashlib.sha256(source).hexdigest()
    doc = json.loads(source)
    candidate = json.loads((folder / "data/candidate.json").read_bytes())
    assert doc["checks"] == candidate["checks"] and doc["distance"] == candidate["distance"]
    assert doc["locality"]["coordinates"] == candidate["locality"]["coordinates"]
    assert [receipt["computed"][k] for k in ("n", "k", "d")] == [27, 17, 3]
    run = receipt["trusted_validation"]
    assert run["structural_result"] == "passed" and run["distance_gate"]["refuted"] is False
    assert receipt["frontier"]["board_advancing"] is True
    print("PR #18371 receipt and submission hashes match the archived inputs.")


def verify_pr(folder, pr, sha, digest):
    evidence = ROOT / folder / "evidence"
    raw = (evidence / "official-receipt.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == digest
    receipt = json.loads(raw)
    file = (evidence / "submission.json").read_bytes()
    doc = json.loads(file)
    sub = receipt["submission"]
    assert sub["head_sha"] == sha and sub["pull_request"] == pr
    assert sub["pr_author"] == "fykuang02"
    assert sub["sha256"] == hashlib.sha256(file).hexdigest()
    assert [receipt["computed"][key] for key in ("n", "k", "d")] == [
        doc["n"], doc["k"], doc["distance"]["d"]]
    run = receipt["trusted_validation"]
    assert run["structural_result"] == "passed" and run["distance_gate"]["refuted"] is False
    assert receipt["frontier"]["board_advancing"] is True
    assert receipt["deduplication"]["exact_duplicate_of"] is None
    print(f"PR #{pr} receipt and submission hashes match.")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for readme in (ROOT / "css").glob("*/README*.md"):
        n = readme.parent.name.split("-")[0]
        for line in readme.read_text(encoding="utf-8").splitlines():
            if line.startswith(r"$$P_{\rm fail}=1-\sum_"):
                assert "^{" + n + "}" in line and "(1-p)^{" + n + "-" in line, readme
    paths = sorted(p for folder in ("data", "variants")
                   for p in (ROOT / "css").glob(f"*/{folder}/*.json")
                   if "checks" in json.loads(p.read_bytes()))
    pairs = {verify_css(p) for p in paths}
    # The four 29-qubit layouts use column lists and the bilayer track.
    # Their dedicated study below checks all four, including the layer penalty.
    assert (len(paths), len(pairs)) == (14, 13)
    verify_receipt()
    verify_pr("css/57-45-3", 19774,
              "014db681ebf126b89671a1f084caf8475c3b7bac",
              "7a07d74da1d61dc6997778d8e605a8be5ca572c5d07ecfd002153cec3501deff")
    verify_pr("css/56-44-3", 19761,
              "694d917777424603ff8c2de00640de71bf246626",
              "cca28910712c53cbe0d890ecd700008af60c9370c6943bb1271579717c0019a8")
    verify_pr("css/55-43-3", 19759,
              "4a49524fbaa2c67f7cf48032dbe39ccfc9b014c4",
              "49353e78f1e81fdcbdf88d9335e428604d1e00f630b765b59d9da14554b52723")
    verify_pr("css/54-42-3", 19740,
              "7d1a3127285691dd6d6f1fa116e8d1ef57a8cbd6",
              "56c5db254a50f991cb072dd91f8cd209a6135413a7d5b5eca717bfe93b9a73d7")
    verify_pr("css/53-41-3", 19731,
              "d79aef73e444892b19407b64bb38812cd10714a5",
              "e11410015ef9d7ca0bcde35c2423b2fcb3c4d38fe007efbf7f69e005f909622f")
    verify_pr("css/52-40-3", 19730,
              "c83832c24350cb922dbebc06132d592e6814160b",
              "9ae2bbca125eed75b5140fd0f3992cba0d021c80dd3af5a104528ba42f2d1d43")
    verify_pr("css/51-39-3", 19716,
              "2193878cd2f5648011032149d3ee3ecfb8263701",
              "272f46ef58766dc78dc30cce3ca97b8a889aae32f2418fe1314434242ccf9d6b")
    verify_pr("css/50-38-3", 19684,
              "01608b86a74d3f46cad89ada2992ee6b0debbad9",
              "3e61900946ae63e1e671035e4ff2dd6cb2afc712e70a320521b67d81c1b4f334")
    verify_pr("css/49-37-3", 19503,
              "8c0589900eee7da94fbdb9c0ea15326861f9cd10",
              "2c5cd6540cf16a656a13834b65d1da2fc1c2eae0e3581726509b958ed66c0cc7")
    verify_pr("css/48-36-3", 19488,
              "38db17ab6754386008eb5a63fbf593cd11ee99bb",
              "716d1ff98380b65b1ccdb966a6ed8e41f6d2ce171457f27bc3a1c9ea3b4ae965")
    verify_pr("css/47-35-3", 19465,
              "3b111a6d20d9f09ed79db154ffc3c0b30ab0f2ce",
              "9026db34c9bb34505683f8627a1756dc938f482604059a0e7062024066e7244f")
    verify_pr("css/46-34-3", 19459,
              "70839fcab48f255577c342a5349da43a2d0bbebe",
              "50ab441950c6a11f545951d71993b1a9239875daef09582396e5a22709ee8997")
    verify_pr("css/45-33-3", 19453,
              "0c271f8d078410f28b0c82ffe07ef0a6318b3048",
              "c915b809f93d4a861dcab71a35c917dbe5bb04cf90ac30c30811044efb8f66cc")
    verify_pr("css/44-32-3", 19431,
              "a35970440c9ae1e63fbc773f60890fce6afcf2b9",
              "a3dc5341e1ac2fcc8c085eb6ea5ab502fdeaa5755e13db92ab0a09c7d9e1b297")
    verify_pr("css/43-31-3", 19424,
              "902aff192f697f84b484d393a2f27f9e78f86bdb",
              "543a2f24ee2473f593a56bdaf930275f8f6138e50f1799650d98c7458f426115")
    verify_pr("css/42-30-3", 19412,
              "ff92bd94875495fad7a8a8a5c1933b59f117cf80",
              "2b0bcf6c542e1155c0f74d2a42a7522753140a3809c13ab58f8b4f7c876d46b1")
    verify_pr("css/41-29-3", 19398,
              "e359af3ce9ca5eee9f1815932cfeef67c2332fa2",
              "67cc1aeb8aedf5e08acb02d5cae116178916cc327679f771dcb50476de9eaa13")
    verify_pr("css/40-28-3", 19392,
              "ccf7a4bdd484d7bdf1e23e52d31a5ad05f94d556",
              "facee3fb74beb8549a93641067a6527be9586adbe1bbb8c412952cdf89713c28")
    verify_pr("css/39-27-3", 19388,
              "d8c1b0723487b6cd76e767d58d864ede31b2e8fc",
              "55d96beca28f34ae94107ae8f715ae98c42c730dab5339db90c8751781f37ef0")
    verify_pr("css/38-26-3", 19368,
              "d5885ed530652fa0450d9cec624e2a7f7c054cf5",
              "ca99576d56e4247a6140bb6acdda80fef00d80fef97ec842af3432da820527e7")
    verify_pr("css/37-25-3", 19355,
              "90ac9873f48f3beaae2c24045e95d9731252fb3f",
              "a1772f3a2d4d450bba17bd6809bcd937f404deb1ab25a427a69a766306ef61a7")
    verify_pr("css/36-24-3", 19334,
              "22245af1dfbe5ce27ac4f85a4164af9981b56ef6",
              "87f78f58d2cdf3199328f3b5c1a367b97686c6fbd02fc6261152f48436dd99ba")
    verify_pr("css/35-23-3", 19330,
              "69bdcd2c03adee30b461e1dead6ac8d856a2cd6d",
              "4c90bcd4de6bcb1fd08bcdd0bf750f21efa4f63a631749bf66baf246aa8d9f5f")
    verify_pr("css/34-22-3", 19326,
              "c11d497d46b41598c2dc61bb5e3860d36a602750",
              "ca4bf9dd2bcf627bb604ebf9a18311b9b806eee9994decf397909d3e9e9bb363")
    verify_pr("css/33-21-3", 19320,
              "63fd527a102615f4ed2e60df1ea7c25b977f33a6",
              "7053daeb8e3a23464a96480f52750be3b47284912f98da6b360bea0147bd9e9d")
    verify_pr("css/32-20-4", 19305,
              "7117b077ac004023770bfc229e46756826d91594",
              "56a0f0ffe9bf7fb05044a61b253feb9dde33b15bae8b00b6634926b7716fc7bb")
    verify_pr("css/28-16-4", 19107,
              "628323870a6e6a5d00d92db786ac85dc87cae63f",
              "d5b632d81be1eec6e515641b0d2a320ee947e69314fbd23e59d0e9ec7715b414")
    verify_pr("css/26-14-4", 19078,
              "c3022ae09fa8307e4ac38693dd5b55783b5e7eee",
              "0dab49e4e95aa3785f4263b6050955ce889d5687d400166e6ff5a4d482e38082")
    verify_pr("css/24-12-4", 19059,
              "1ca933786fda82581babe62127f87ba46244241a",
              "4bead0f7dd99bb2f6229a586047c5ac3013f78c2b3be86b6d01f810c0a8e0a8e")
    verify_pr("css/22-10-4", 19038,
              "a20ce0e3f22e05741a81ec87cb384ba26f00caff",
              "311d18c122bf4b91b697b973cdb0dcf9c9a81608681bb1f3bc5382874ba00abe")
    verify_pr("css/20-8-4", 18604,
              "e69584196b811ae35c89bd5a1cfd66fc56b267b9",
              "ccda495883fa02bacc5deadfab68c8408f67c936fa47ab8bef14b29a8ed3f928")
    verify_pr("css/17-7-3", 18593,
              "4ab2e955574561ccfd9ec7a9482d1651b84ed7b8",
              "4348cf4afe02b6d184fde20bd3dc26abe6d952be10ce637da83d5d638a38f4d1")
    verify_pr("css/18-8-3", 18579,
              "7b8f077df229a3bc76aaa4405e487dc839b7f1ac",
              "900cd223d6d6ea29ba489053bc5e18476e9ecaf0ac8332ab3e861880fad71e0a")
    verify_pr("css/19-9-3", 18568,
              "2d879f8513a6e11a5108cb6013c9cea5179243e5",
              "6bfc24cd0105739ef28511876a48338bda50dbcb0849fb42fe0d87af41bfc2bf")
    verify_pr("css/20-10-3", 18452,
              "30e25e6f914b6638dca2b96794346d8f20ac313c",
              "e35c77b6b7d8068a611c73dae55e59e91a117e5c786ae702a9ef0831416c50a8")
    verify_pr("css/21-11-3", 18442,
              "e3609460b25a6ff11e979ce6e78679f5d18bdf2e",
              "53b7412c04bf72158498401f018482ca18735c4862786643e0ca41ce2e5a565f")
    verify_pr("css/22-12-3", 18430,
              "44811c28b18f8b1bc97e70aa245403294561fb38",
              "3a487a6d8cc382f2fc4c0204e79904596db9de7473f17e5575b8ab31d16e21a1")
    verify_pr("css/24-14-3", 18424,
              "c7c1ffbda14cd3917315a44ef972fcae8b629604",
              "230bcceb976559640948af8033c0af6499b0a568467dc8204604dca883c5a62b")
    verify_pr("css/23-13-3", 18416,
              "d9d62f2eaa1d1ef600afc98eb74de6a712981ac3",
              "2cfed8a0890902c4966543879f4d1ab700ec80c3077e6ec34bdd909b3b7147d3")
    verify_pr("css/30-20-3", 18412,
              "6925b91c60978f4e1bc21d4aefb26fbb462921e1",
              "70671d4af089aad4f8a95818cac031159b38dd5bb3c5e1ef4d9b3a1da57167e5")
    verify_pr("css/29-19-3", 18407,
              "451a78466dc99c4b63e214347de0242be674a53f",
              "ed9e8d72eb32369601197a51fb5b974e3621b364639f132329fe7cb5781cdd5b")
    verify_pr("css/28-18-3", 18373,
              "2aa4e19c22d4d31730c889a7488aa0229d9882b7",
              "47f0bcec4adbd5f2f4fe608ccac9f979d51553eb348e589ac29467764f2bf362")
    verify_pr("stabilizer/13-6-3", 18372,
              "e2659a1049b0fbdda73a11d1762982035e9a3173",
              "71e29610716bac592a208b40d7990ccd7269a9ea155d8d10bc41f7a6d280cafc")
    for folder, command in STUDIES:
        print(f"\n{folder} / {command}", flush=True)
        subprocess.run([sys.executable, "-B", command], cwd=ROOT / folder, check=True)
    print("All collection checks passed.")


if __name__ == "__main__":
    main()
