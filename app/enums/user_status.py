"""用户状态枚举"""

from enum import IntEnum


class UserStatus(IntEnum):
    """用户状态"""

    DISABLED = 0
    ENABLE = 1

    @staticmethod
    def is_enabled(status: int) -> bool:
        """是否启用

        Args:
            status(int): 用户状态值
        Returns:
            是否启用
        """
        return status == UserStatus.ENABLE.value

    @staticmethod
    def is_disabled(status: int) -> bool:
        """是否禁用

        Args:
            status(int): 用户状态值
        Returns:
            是否禁用
        """
        return status == UserStatus.DISABLED.value
