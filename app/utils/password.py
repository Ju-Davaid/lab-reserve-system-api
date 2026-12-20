import bcrypt


def hash_password(password: str) -> str:
    """哈希密码
    Args:
        password (str): 原始密码
    Returns:
        哈希后的密码
    """
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, hashed_password: str) -> bool:
    """验证密码是否匹配哈希后的密码
    Args:
        password (str): 原始密码
        hashed_password (str): 哈希后的密码
    Returns:
        如果密码匹配则返回True，否则返回False
    """
    return bcrypt.checkpw(password.encode("utf-8"), hashed_password.encode("utf-8"))
