"""Abstract base classes for Skulpt."""


def abstractmethod(func):
    func.__isabstractmethod__ = True
    return func


def _isabstract(value):
    if getattr(value, '__isabstractmethod__', False):
        return True
    if isinstance(value, property):
        return any(getattr(func, '__isabstractmethod__', False)
                   for func in (value.fget, value.fset, value.fdel) if func is not None)
    if isinstance(value, (classmethod, staticmethod)):
        return getattr(getattr(value, '__func__', None), '__isabstractmethod__', False)
    return False


class ABCMeta(type):
    def __new__(metacls, name, bases, namespace):
        cls = type.__new__(metacls, name, bases, namespace)
        names = set()
        for base in bases:
            names.update(getattr(base, '__abstractmethods__', ()))
        names.update(key for key, value in namespace.items() if _isabstract(value))
        abstract = set()
        for key in names:
            for base in cls.__mro__:
                if key in base.__dict__:
                    if _isabstract(base.__dict__[key]):
                        abstract.add(key)
                    break
        cls.__abstractmethods__ = frozenset(abstract)
        return cls

    def __call__(cls, *args, **kwargs):
        if cls.__abstractmethods__:
            raise TypeError("Can't instantiate abstract class %s with abstract methods %s" %
                            (cls.__name__, ', '.join(sorted(cls.__abstractmethods__))))
        return type.__call__(cls, *args, **kwargs)


class ABC(metaclass=ABCMeta):
    pass
