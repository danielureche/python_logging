import logging

# Module Logger
logger = logging.getLogger(__name__)

# User dictionary (id: name)
users = {}

def add_user(id, name):
    if id in users:
        logger.warning(f"User with id {id} already exists")
        return False
    users[id] = name
    logger.info(f"User added: {id} -> {name}")
    return True

def delete_user(id):
    name = users.pop(id, None)
    if name is None:
        logger.error(f"User with id: {id} does not exists")
        return False
    logger.info(f"User deleted: {id} -> {name}")
    return True

def show_users():
    logger.debug(f"Actual users: {users}")
    return users.copy()
