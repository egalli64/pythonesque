"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Download flags of top 20 countries by population - concurrent.futures
"""
from concurrent import futures
from e02_flags import save_flag, get_flag, main


def download_one(cc: str) -> str:
    """Each worker executes this function"""
    image = get_flag(cc)
    save_flag(image, f'{cc}.gif')
    # the output stream is shared among the threads, this critical region should be protected with a lock
    print(cc, end=' ', flush=True)
    return cc


def download_many(cc_list: list[str]) -> int:
    # run a ThreadPoolExecutor, on exit it shuts down blocking until all the threads are done.
    with futures.ThreadPoolExecutor() as executor:
        # download_one is called concurrently from multiple threads, the result is a generator for all the results
        res = executor.map(download_one, sorted(cc_list))

    # here the generator is realized, possibly throwing an exception in case of internal failure
    return len(list(res))


if __name__ == '__main__':
    # the output won't be ordered (parallel execution), and could get garbled (output stream is shared and not locked)
    main(download_many)
