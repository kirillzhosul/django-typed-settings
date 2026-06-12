from .keys import env_key, env_key_flag


class Environ:
    @classmethod
    def bool(cls, key: str, default: bool | None) -> bool:
        return env_key_flag(key=key, default=default)

    @classmethod
    def int[T: int | None](cls, key: str, default: T) -> int | T:
        return env_key(key, as_type=int, default=default)

    @classmethod
    def float[T: float | None](cls, key: str, default: T) -> float | T:
        return env_key(key, as_type=float, default=default)


Env = Environ
