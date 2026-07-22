import sys
from commands_expense_tracker import (add_expense,list_expenses,
                                      delete_expense, summary_expenses)

def cli_parser():
    args = sys.argv[1:] #Excludes the name of the file.
    #expense-tracker add --description "Lunch" --amount 20
    #        0        1        2          3        4     5

    if len(args) == 0:
        command = None
        pairs = {}
    elif len(args) == 1:
        command = args[0]
        arguments = []
        pairs = {}
    elif len(args) > 1:
        command = args[0]
        arguments = args[1:]
        pairs = {}

        for index, item in enumerate(arguments):
            if item.startswith("--"):
                if len(arguments) >= index + 2:
                    if not arguments[index+1].startswith("--"):
                        pairs[item[2:]] = arguments[index + 1]
                    else:
                        pairs[item[2:]] = None
                else:
                    pairs[item[2:]] = None

    return command, pairs

command, pairs = cli_parser()

if command == "add":
    add_expense(pairs)
elif command == "list":
    list_expenses()
elif command == "delete":
    delete_expense()
elif command == "summary":
    summary_expenses()