import re
from ..Script import Script

class StagedDualFans(Script):
    def getSettingDataString(self):
        return """{
            "name": "Staged Dual Cooling Fans (0-50% P0, 50-100% P1)",
            "key": "StagedDualFans",
            "metadata": {},
            "version": 2,
            "settings": {}
        }"""

    def execute(self, data):
        for layer_index, layer in enumerate(data):
            lines = layer.split("\n")
            out = []
            for line in lines:
                m = re.match(r"^\s*M106\s+(?:P0\s+)?S([\d.]+)(.*)", line)
                if m:
                    s = int(round(float(m.group(1))))
                    rest = m.group(2)
                    if s <= 127:
                        p0 = min(255, int(round(s * 255.0 / 127.0)))
                        p1 = 0
                    else:
                        p0 = 255
                        p1 = min(255, int(round((s - 127) * 255.0 / 128.0)))
                    out.append("M106 P0 S{}{}".format(p0, rest))
                    out.append("M106 P1 S{}{}".format(p1, rest))
                elif re.match(r"^\s*M107\b", line):
                    out.append("M106 P0 S0")
                    out.append("M106 P1 S0")
                else:
                    out.append(line)
            data[layer_index] = "\n".join(out)
        return data
