
📋 CLI Task Manager
A command-line to-do application built with Python that stores tasks persistently using JSON — so your tasks are saved even after you close the terminal.
🚀 Features
✅ Add tasks with priority levels (High / Medium / Low)
📋 View all tasks, or filter by pending or completed
🎯 Mark tasks as done
🗑️ Delete individual tasks or clear all completed at once
💾 Persistent storage via local JSON file
🔴🟡🟢 Color-coded priority display
🛠️ Tech Stack
Language: Python 3
Storage: JSON (no database required)
Libraries: json, os, datetime (all built-in)
⚙️ Installation & Setup
Clone the repository
git clone https://github.com/Anish-Mohapatra/cli-task-manager.git
cd cli-task-manager
Run the app (No external libraries needed!)
python task_manager.py
🧑‍💻 Usage
task-manager> add Buy groceries
task-manager> add Submit assignment high
task-manager> add Read a book low
task-manager> view
task-manager> view pending
task-manager> done 1
task-manager> view completed
task-manager> delete 2
task-manager> clear
task-manager> quit
Available Commands
Command
Description
add <title> [priority]
Add a new task (priority: high/medium/low)
view
View all tasks
view pending
View only incomplete tasks
view completed
View only completed tasks
done <id>
Mark a task as completed
delete <id>
Delete a task by ID
clear
Remove all completed tasks
help
Show help menu
quit / exit
Exit the application
📁 Project Structure
cli-task-manager/
│
├── task_manager.py   # Main application file
├── tasks.json        # Auto-generated task storage (gitignored)
└── README.md         # Project documentation
💡 What I Learned
Designing a clean command-line interface (CLI)
Working with JSON for persistent data storage
Applying Object-Oriented thinking through modular functions
Handling edge cases and user input validation
📌 Future Improvements
[ ] Add due dates and deadline reminders
[ ] Export tasks to CSV
[ ] Add task categories/tags
[ ] Build a simple GUI with tkinter
📄 License
MIT License — feel free to use and modify!