# 📋 User Registry System with Professional Logging

A Python exercise that demonstrates how to implement a professional logging system across multiple modules, using rotating file handlers and per-module loggers.

---

## 🎯 Objective

- Manage users in a dictionary (add, delete, display).
- Log all actions using Python's built-in `logging` module.
- Use **per-module loggers** with `getLogger(__name__)`.
- Save logs to a **rotating file** (max 2 KB, 3 backups).
- Display logs simultaneously in the **console**.

---

## 📁 Project Structure

```
python_logging/
├── main.py        # Entry point: logging setup and operation simulation
├── users.py       # Users module: business logic with per-module logging
└── app.log        # Auto-generated log file (created at runtime)
```

---

## 📄 File Descriptions

### `main.py`
Configures the **root logger** globally. Sets up two handlers:
- **`RotatingFileHandler`** — writes logs to `app.log` with a 2 KB size limit and 3 backup files.
- **`StreamHandler`** — mirrors logs to the console.

After configuration, it simulates user operations to exercise all log levels.

### `users.py`
Contains the user management logic. Uses a **module-level logger** (`getLogger(__name__)`) so log messages are clearly identified by their source module.

| Function | Description | Log Level |
|---|---|---|
| `add_user(id, name)` | Adds a user to the dictionary | `INFO` (success), `WARNING` (duplicate ID) |
| `delete_user(id)` | Removes a user by ID | `INFO` (success), `ERROR` (not found) |
| `show_users()` | Displays the current user dictionary | `DEBUG` |

---

## ⚙️ Log Format

```
YYYY-MM-DD HH:MM:SS [LEVEL] (module_name) message
```

**Example output:**
```
2024-01-15 10:23:01 [INFO]    (users) User added: 1 -> Bryan
2024-01-15 10:23:01 [INFO]    (users) User added: 2 -> Ana
2024-01-15 10:23:01 [WARNING] (users) User with id 1 already exists
2024-01-15 10:23:01 [ERROR]   (users) User with id: 3 does not exist
2024-01-15 10:23:01 [INFO]    (users) User deleted: 2 -> Ana
2024-01-15 10:23:01 [DEBUG]   (users) Actual users: {1: 'Bryan'}
2024-01-15 10:23:01 [INFO]    (__main__) Log from main
```

---

## 🔄 Log Rotation

The `RotatingFileHandler` is configured as follows:

| Parameter | Value |
|---|---|
| `maxBytes` | `2000` (≈ 2 KB) |
| `backupCount` | `3` |
| Backup files | `app.log.1`, `app.log.2`, `app.log.3` |

When `app.log` reaches 2 KB, it is renamed to `app.log.1`, and a new `app.log` is created. Up to 3 backups are kept before the oldest is discarded.

---

## 🚀 How to Run

```bash
# Navigate to the project directory
cd practice_logging

# Run the main script
python main.py
```

---

## 📚 Key Concepts

- **`logging.getLogger(__name__)`** — creates a logger named after the current module, making it easy to trace which module generated each log entry.
- **Log levels** (from lowest to highest): `DEBUG` → `INFO` → `WARNING` → `ERROR` → `CRITICAL`
- **Root logger** — the parent of all loggers; configuring it in `main.py` applies settings globally across all imported modules.
- **Handler inheritance** — child loggers (e.g., `users`) propagate their records up to the root logger, which then dispatches them to both the file and console handlers.
