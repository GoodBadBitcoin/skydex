"""Stops this process (only) if it uses more than limit_gb, or if free RAM falls below min_free_gb.
PORTABLE: on systems other than Windows the guard does nothing."""
import sys
if sys.platform != "win32":
    def system(): return (0.0, 0.0)
    def process(): return (0.0, 0.0)
    def start(limit_gb, min_free_gb=1.0): pass
else:
    import ctypes as C, ctypes.wintypes as W, threading, time, os, sys
    class MS(C.Structure):
        _fields_=[("dwLength",W.DWORD),("load",W.DWORD)]+[(k,C.c_ulonglong) for k in ("total","avail","tpf","apf","tv","av","aev")]
    class PM(C.Structure):
        _fields_=[("cb",W.DWORD),("pf",W.DWORD)]+[(k,C.c_size_t) for k in ("peak_ws","ws","a","b","c","d","pagefile","peak_pagefile")]
    k=C.WinDLL("kernel32"); k.GetCurrentProcess.restype=W.HANDLE
    k.K32GetProcessMemoryInfo.argtypes=[W.HANDLE,C.POINTER(PM),W.DWORD]
    def system():
        m=MS(); m.dwLength=C.sizeof(m); k.GlobalMemoryStatusEx(C.byref(m)); return m.total/2**30, m.avail/2**30
    def process():
        p=PM(); p.cb=C.sizeof(p); k.K32GetProcessMemoryInfo(k.GetCurrentProcess(),C.byref(p),p.cb); return p.pagefile/2**30, p.peak_pagefile/2**30
    def start(limit_gb, min_free_gb=1.0):
        def loop():
            while True:
                u,f=process()[0],system()[1]
                if u>limit_gb or f<min_free_gb:
                    print(f"MEMGUARD stop: using {u:.2f} GB, free {f:.2f} GB",flush=True); sys.stdout.flush(); os._exit(99)
                time.sleep(0.2)
        threading.Thread(target=loop,daemon=True).start()
    if __name__=="__main__": print("total %.1f GB, free %.1f GB"%system(), "process %.3f peak %.3f"%process())
