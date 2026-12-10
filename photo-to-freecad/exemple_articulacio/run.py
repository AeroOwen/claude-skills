#!/usr/bin/env python3
"""Executa un script del pipeline dins FreeCAD (servidor CADPilot XML-RPC a localhost:9875).
Us:  python3 run.py scripts/01_build.py [--out DIR]
Substitueix @@WORK@@ (carpeta scripts/) i @@OUT@@ (carpeta de sortida, per defecte ./sortida) per rutes absolutes."""
import sys, os, xmlrpc.client
here=os.path.dirname(os.path.abspath(__file__))
args=sys.argv[1:]; out=os.path.join(here,"sortida")
if "--out" in args: i=args.index("--out"); out=os.path.abspath(args[i+1]); del args[i:i+2]
os.makedirs(out,exist_ok=True)
code=open(args[0]).read().replace("@@WORK@@",os.path.join(here,"scripts")).replace("@@OUT@@",out)
r=xmlrpc.client.ServerProxy("http://localhost:9875",allow_none=True).execute_code(code)
print(r.get("message") or r.get("error") or r)
