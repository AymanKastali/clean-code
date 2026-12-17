import json


def proc(d, f=False):
    # process
    r = []
    for x in d:
        if x["t"] == "a":
            if x["q"] > 0:
                p = x["q"] * x["p"]
                if x["q"] > 10:
                    p = p * 0.9
                r.append({"id": x["id"], "tot": p})
        elif x["t"] == "b":
            if x["q"] > 0:
                p = x["q"] * x["p"]
                if x["q"] > 10:
                    p = p * 0.9
                p = p + 5
                r.append({"id": x["id"], "tot": p})
    if f:
        try:
            open("out.json", "w").write(json.dumps(r))
        except:
            pass
    return r


class Mgr:
    def __init__(self):
        self.data = []

    def add(self, o):
        self.data.append(o)

    def get_total(self, customer):
        t = 0
        for o in self.data:
            if o["customer"]["address"]["country"] == "AE":
                t += o["tot"] * 1.05
            else:
                t += o["tot"]
        return t
