def generator_1():
    for i in range(3):
        yield i+1

def generator_2():
    yield 1
    yield 2
    yield 3

def generator_3():
    num = yield 1
    print(f"This data {num} is input to the generator")
    # yield num
    yield 2
    # yield 3

def generator_4():
    num = yield 1
    print(f"This data {num} is input to the generator")
    try:
        yield 2
    except ValueError:
        print("ValueError")
    yield 3

def test_generator():
    # gen = generator_2()
    # print(f'First generated data displayed is {next(gen)}.')
    # print(f'Second generated data displayed is {next(gen)}.')
    # print(f'Third generated data displayed is {next(gen)}.')
    # print(f'Fourth generated data displayed is {gen}.')

    # gen = generator_3()
    # print(f'Used next() - {next(gen)}.')
    # print(f'Used send {gen.send(10)}.')
    # print(f'Used next() - {next(gen)}.')
    # print(f'Used next() - {next(gen)}.')

    gen = generator_4()
    print(f'Used next() - {next(gen)}.')
    print(f'Used gen.send() - {gen.send(101)}.')
    gen.throw(ValueError)
    print(f'Used next() - {next(gen)}.')
    
    gen.close()


def find_bigger_than_5(number: int) -> tuple[bool, float]:
    if number > 5:
        return True, number
    else:
        return False, float('-inf')

def test_assert(number: int):
    success, result = find_bigger_than_5(number)
    # 修改assert语句的语法，使用正确的格式：assert condition, message
    assert success, f'Number {number} is not greater than 5, result is {result}'
    print(f'Number {number} is greater than 5, result is {result}')
    
def main():
    # test_assert(6)
    test_generator()

if __name__ == '__main__':
    main()