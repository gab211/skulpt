"""A compact implementation of Enum and IntEnum."""

class auto:
    pass


class _EnumMeta(type):
    def __new__(metacls, name, bases, namespace):
        candidates = []
        for key, value in list(namespace.items()):
            if not key.startswith('_') and not callable(value) and not isinstance(value, (classmethod, staticmethod, property)):
                candidates.append((key, value))
                del namespace[key]
        cls = type.__new__(metacls, name, bases, namespace)
        cls._member_names = []
        cls._members = {}
        next_value = 1
        for key, value in candidates:
            if isinstance(value, auto):
                value = next_value
            if isinstance(value, int):
                next_value = value + 1
            member = None
            for existing in cls._members.values():
                if existing.value == value:
                    member = existing
                    break
            if member is None:
                if issubclass(cls, int):
                    member = int.__new__(cls, value)
                else:
                    member = object.__new__(cls)
                member._name = key
                member._value = value
                cls._member_names.append(key)
            cls._members[key] = member
            setattr(cls, key, member)
        return cls

    def __call__(cls, value):
        if isinstance(value, cls):
            return value
        for member in cls._members.values():
            if member.value == value:
                return member
        raise ValueError('%r is not a valid %s' % (value, cls.__name__))

    def __iter__(cls):
        return iter([cls._members[name] for name in cls._member_names])

    def __len__(cls):
        return len(cls._member_names)

    def __getitem__(cls, name):
        return cls._members[name]

    @property
    def __members__(cls):
        return cls._members.copy()


class Enum(metaclass=_EnumMeta):
    @property
    def name(self):
        return self._name

    @property
    def value(self):
        return self._value

    def __str__(self):
        return '%s.%s' % (self.__class__.__name__, self._name)

    def __repr__(self):
        return '<%s.%s: %r>' % (self.__class__.__name__, self._name, self._value)


class IntEnum(int, Enum):
    pass


def unique(cls):
    aliases = [name for name, member in cls.__members__.items() if name != member.name]
    if aliases:
        raise ValueError('duplicate values found in %s: %s' % (cls.__name__, ', '.join(aliases)))
    return cls