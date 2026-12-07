#For use with Creality Slicer 4.8.2, Untested with any other slicer.
#Download the script and place it in your slicer installation folder, something like: C:\Program Files\Creality Slicer 4.8.2\plugins\PostProcessingPlugin\scripts
#Restart slicer, click "Extensions" - "Post Processing" - "Modify G-Code" - Add a script - "Staged Dual Cooling Fans (0-50% P0, 50-100% P1)
#Script will slice with both fans in mind, 25% slicer speed = 1 fan at 50%, 50% slicer speed = 1 fan at 100%, 100% slicer speed = 2 fans at 100% etc.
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
                m = re.match(r"^M106\s+S(\d+)(.*)", line)
                if m:
                    s = int(m.group(1))
                    rest = m.group(2)
                    if s <= 127:
                        p0 = min(255, int(round(s * 255.0 / 127.0)))
                        p1 = 0
                    else:
                        p0 = 255
                        p1 = min(255, int(round((s - 127) * 255.0 / 128.0)))
                    out.append("M106 P0 S{0}{1}".format(p0, rest))
                    out.append("M106 P1 S{0}{1}".format(p1, rest))
                elif line.startswith("M107"):
                    out.append("M106 P0 S0")
                    out.append("M106 P1 S0")
                else:
                    out.append(line)
            data[layer_index] = "\n".join(out)
        return data
