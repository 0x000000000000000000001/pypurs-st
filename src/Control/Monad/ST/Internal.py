# pypurs: raw
class _STRef:
    __slots__ = ("value",)

    def __init__(self, value):
        self.value = value


def map_(f):
    def _g(a):
        def _st():
            return f(a())

        return _st

    return _g


def pure_(a):
    def _st():
        return a

    return _st


def bind_(a):
    def _g(f):
        def _st():
            return f(a())()

        return _st

    return _g


def run(f):
    return f()


def _while_st(f):
    def _g(a):
        def _st():
            while f():
                a()

        return _st

    return _g


def _for_st(lo):
    def _g1(hi):
        def _g2(f):
            def _st():
                for i in range(lo, hi):
                    f(i)()

            return _st

        return _g2

    return _g1


globals()["while"] = _while_st
globals()["for"] = _for_st


def foreach(xs):
    def _g(f):
        def _st():
            for x in xs:
                f(x)()

        return _st

    return _g


def new(val):
    def _st():
        return _STRef(val)

    return _st


def read(ref):
    def _st():
        return ref.value

    return _st


def modifyImpl(f):
    def _g(ref):
        def _st():
            t = f(ref.value)
            ref.value = t["state"]
            return t["value"]

        return _st

    return _g


def write(a):
    def _g(ref):
        def _st():
            ref.value = a
            return a

        return _st

    return _g
