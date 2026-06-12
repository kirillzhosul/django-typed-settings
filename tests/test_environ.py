from typing import Annotated

from django_typed_settings import Environ, env_key_flag

env = Environ()
my_flag = env_key_flag("key", default=None)
