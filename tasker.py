#!/usr/bin/env python3
import argparse
import json
from pathlib import Path

APP_VERSION = "1.1.0-alpha"
DATA_FILE = Path.home() / ".tasker_tasks.json"


def load_tasks():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


def add_task(title):
    tasks = load_tasks()
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f"[+] Task added: {title}")


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for idx, task in enumerate(tasks, start=1):
        status = "x" if task["done"] else " "
        print(f"{idx}. [{status}] {task['title']}")


def complete_task(index):
    tasks = load_tasks()
    if 1 <= index <= len(tasks):
        tasks[index - 1]["done"] = True
        save_tasks(tasks)
        print(f"[x] Completed: {tasks[index - 1]['title']}")
    else:
        print(f"[!] Invalid task number: {index}")


def main():
    parser = argparse.ArgumentParser(
        prog="tasker",
        description=f"Tasker CLI v{APP_VERSION} - Simple terminal task manager",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", type=str, help="Task description")

    subparsers.add_parser("list", help="List all tasks")

    done_parser = subparsers.add_parser("done", help="Mark a task as done")
    done_parser.add_argument("index", type=int, help="Task number to complete")

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.title)
    elif args.command == "list":
        list_tasks()
    elif args.command == "done":
        complete_task(args.index)


if __name__ == "__main__":
    main()