import sys

args = sys.argv[1:]

command = args[0]
arguments = args[1:]

pairs = {}

for index, item in enumerate(arguments):
    if item.startswith("--"):
        pairs[item[2:]] = arguments[index + 1]

print(command)
print(pairs)