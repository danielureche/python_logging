import logging
from logging.handlers import RotatingFileHandler
import users #Users module

# Logging global configuration
formatter = logging.Formatter("%(asctime)s [%(levelname)s] (%(name)s) %(message)s",
                              datefmt="%Y-%m-%d %H:%M:%S")

# Rotating File Handler
file_handler = RotatingFileHandler("app.log", maxBytes=2000, backupCount=3)
file_handler.setFormatter(formatter)

# Console Handler
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)


# Logging root configuration
root_logger = logging.getLogger()
root_logger.setLevel(logging.DEBUG)
root_logger.addHandler(file_handler)
root_logger.addHandler(console_handler)

# Use logger from the module
logger = logging.getLogger(__name__)

# Simulation of operations
users.add_user(1, "Bryan")
users.add_user(2, "Ana")
users.add_user(1, "Luis")  # test warning
users.delete_user(3)       # test error
users.delete_user(2)
users.show_users()

logger.info("Log desde main")
