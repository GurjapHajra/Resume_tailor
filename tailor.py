import subprocess
import os

results = subprocess.run(
    ["pdflatex", "cover.tex"], stdout=subprocess.PIPE, stderr=subprocess.PIPE
)

print(results.stdout.decode("utf-8"))
print(results.stderr.decode("utf-8"))

os.remove("cover.aux")
os.remove("cover.log")
os.remove("cover.out")
