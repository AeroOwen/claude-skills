import sys, xmlrpc.client as x
s = x.ServerProxy("http://localhost:9875", allow_none=True)
def run(code):
    return s.execute_code(code)
if __name__ == "__main__":
    r = run(open(sys.argv[1]).read())
    print(("OK: " + str(r.get("message"))) if r.get("success") else ("ERROR: " + str(r.get("error"))))
