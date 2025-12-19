import os


def get_proxies_from_env(env=None):
    """Return proxy mapping built from UNBLOCK_USER/UNBLOCK_PASS environment vars.

    Raises RuntimeError if variables are missing.
    """
    if env is None:
        env = os.environ

    user = env.get("UNBLOCK_USER")
    pwd = env.get("UNBLOCK_PASS")
    if not user or not pwd:
        raise RuntimeError("UNBLOCK_USER and UNBLOCK_PASS must be set in the environment")

    proxy = f"http://{user}:{pwd}@unblock.oxylabs.io:60000"
    return {"http": proxy, "https": proxy}
