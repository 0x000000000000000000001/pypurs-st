# pypurs: raw
def _mk_st_fn(n):
    def _mk(fn):
        def _wrapped(*args):
            cur = fn
            for i in range(n):
                cur = cur(args[i])
            return cur()

        return _wrapped

    return _mk


def _run_st_fn(n):
    def _run(fn):
        def _collect(acc):
            if len(acc) == n:

                def _st():
                    return fn(*acc)

                return _st
            return lambda x: _collect([*acc, x])

        return _collect([])

    return _run


mkSTFn1 = _mk_st_fn(1)
mkSTFn2 = _mk_st_fn(2)
mkSTFn3 = _mk_st_fn(3)
mkSTFn4 = _mk_st_fn(4)
mkSTFn5 = _mk_st_fn(5)
mkSTFn6 = _mk_st_fn(6)
mkSTFn7 = _mk_st_fn(7)
mkSTFn8 = _mk_st_fn(8)
mkSTFn9 = _mk_st_fn(9)
mkSTFn10 = _mk_st_fn(10)

runSTFn1 = _run_st_fn(1)
runSTFn2 = _run_st_fn(2)
runSTFn3 = _run_st_fn(3)
runSTFn4 = _run_st_fn(4)
runSTFn5 = _run_st_fn(5)
runSTFn6 = _run_st_fn(6)
runSTFn7 = _run_st_fn(7)
runSTFn8 = _run_st_fn(8)
runSTFn9 = _run_st_fn(9)
runSTFn10 = _run_st_fn(10)
