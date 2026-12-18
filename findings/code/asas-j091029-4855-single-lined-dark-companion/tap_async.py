"""Run one ADQL query on the Gaia archive as an async job and save the CSV.
usage: python -I tap_async.py out.csv "ADQL"  """
import sys, time, urllib.request, urllib.parse, re
BASE = "https://gea.esac.esa.int/tap-server/tap/async"
def post(url, data):
    req = urllib.request.Request(url, data=urllib.parse.urlencode(data).encode())
    return urllib.request.urlopen(req, timeout=120)
def run(out, adql):
    for attempt in range(5):
        try:
            r = post(BASE, {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "PHASE": "RUN", "QUERY": adql})
            job = r.geturl()
            break
        except Exception as e:
            print("submit failed", e, flush=True); time.sleep(15)
    else:
        raise SystemExit("could not submit")
    print("job", job, flush=True)
    t0 = time.time()
    while True:
        try:
            ph = urllib.request.urlopen(job + "/phase", timeout=60).read().decode().strip()
        except Exception as e:
            print("phase err", e, flush=True); time.sleep(10); continue
        if ph in ("COMPLETED", "ERROR", "ABORTED"): break
        time.sleep(5 if time.time() - t0 < 60 else 20)
    print("phase", ph, round(time.time() - t0), "s", flush=True)
    if ph != "COMPLETED":
        try: print(urllib.request.urlopen(job + "/error", timeout=60).read().decode()[:2000])
        except Exception as e: print(e)
        raise SystemExit(1)
    for attempt in range(5):
        try:
            urllib.request.urlretrieve(job + "/results/result", out); break
        except Exception as e:
            print("download err", e, flush=True); time.sleep(15)
    print("saved", out, flush=True)
if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2])
