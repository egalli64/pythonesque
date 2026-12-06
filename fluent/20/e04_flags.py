"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Download flags of top countries by population - ThreadPoolExecutor w/ as_completed
"""
from concurrent import futures

from e02_flags import main
from e03_flags import download_one


def download_many(cc_list: list[str]) -> int:
    """Limit the number of countries to download, and use the futures explicitly"""
    cc_list = cc_list[:5]

    # limit the number of workers to show its effect
    with futures.ThreadPoolExecutor(max_workers=3) as executor:
        to_do: list[futures.Future] = []

        # sorting the list is not very useful, the execution is parallelized (by max_workers)
        for cc in sorted(cc_list):
            # schedule a callable for execution, return a future representing the pending operation
            future = executor.submit(download_one, cc)
            to_do.append(future)
            # let's see each country code with the associated future (with its state)
            print(f'Scheduled for {cc}: {future}')

        # as_completed() yields a future as soon as it completes
        for future in futures.as_completed(to_do):
            # extract the result from the current completed future and print it
            res: str = future.result()
            print(f'{future} result: {res}')

    return len(to_do)


if __name__ == '__main__':
    main(download_many)
