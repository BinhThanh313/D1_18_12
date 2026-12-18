import json, os, sys


def proc(d, t):
    r = []
    tot = 0
    for i in d:
        if i["status"] != "cancelled":
            if i["status"] == "paid" or i["status"] == "shipped":
                s = 0
                for x in i["items"]:
                    s = s + x["price"] * x["qty"]
                if t == "vip":
                    s = s - s * 0.1
                else:
                    if s > 500000:
                        s = s - s * 0.05
                s = s + s * 0.1
                tot = tot + s
                r.append(str(i["id"]) + ": " + str(round(s)))
    try:
        avg = tot / len(r)
    except:
        avg = 0
    r.append("TOTAL: " + str(round(tot)))
    r.append("AVG: " + str(round(avg)))
    return r
