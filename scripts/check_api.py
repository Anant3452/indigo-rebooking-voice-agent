"""Contract test: sends the calls our tools make to the Mesa sandbox and checks the replies."""
import urllib.parse
from common import env, http, need

BASE = "https://api-production-ace1b4c4.up.railway.app/v1/airline/"
CASES = [
    ("Verify Sharma", "GET", "bookings", {"pnr": "SB7K2P", "last_name": "Sharma"}, 200, "status", "cancelled"),
    ("Wrong last name", "GET", "bookings", {"pnr": "SB7K2P", "last_name": "Kumar"}, 404, "error", "BOOKING_NOT_FOUND"),
    ("Unknown PNR", "GET", "bookings", {"pnr": "SB0000", "last_name": "Sharma"}, 404, "error", "BOOKING_NOT_FOUND"),
    ("PNR with spaces, lower case name", "GET", "bookings", {"pnr": "S B 7 K 2 P", "last_name": "sharma"}, 200, "pnr", "SB7K2P"),
    ("Missing last name", "GET", "bookings", {"pnr": "SB7K2P"}, 422, "field", "last_name"),
    ("Alternatives", "GET", "alternatives", {"pnr": "SB7K2P"}, 200, "pnr", "SB7K2P"),
    ("Rebook option 1", "POST", "rebook", {"pnr": "SB7K2P", "option_id": "OPT-1"}, 200, "seat", "14C"),
    ("Rebook option 3", "POST", "rebook", {"pnr": "SB7K2P", "option_id": "OPT-3"}, 200, "seat", "8D"),
    ("Full option", "POST", "rebook", {"pnr": "SB8M4Q", "option_id": "OPT-1"}, 409, "available", ["OPT-2"]),
    ("Rebook Gupta option 2", "POST", "rebook", {"pnr": "SB8M4Q", "option_id": "OPT-2"}, 200, "seat", "17F"),
    ("Unknown option", "POST", "rebook", {"pnr": "SB7K2P", "option_id": "OPT-9"}, 404, "error", "OPTION_NOT_FOUND"),
    ("Refund Das", "POST", "refund", {"pnr": "SB3D6W"}, 200, "refund_id", "RF-9698"),
]

if __name__ == "__main__":
    values = env()
    need(values, "MESA_API_KEY")
    failed = 0
    for name, method, path, data, want, field, expected in CASES:
        url = BASE + path + ("?" + urllib.parse.urlencode(data) if method == "GET" else "")
        status, reply = http(method, url, values["MESA_API_KEY"], data if method == "POST" else None)
        ok = status == want and isinstance(reply, dict) and reply.get(field) == expected
        failed += not ok
        print("PASS" if ok else "FAIL", name, status)
    status, _ = http("GET", BASE + "bookings?pnr=SB7K2P&last_name=Sharma", "wrong-key")
    failed += status != 401
    print("PASS" if status == 401 else "FAIL", "Wrong key", status)
    raise SystemExit(1 if failed else 0)
