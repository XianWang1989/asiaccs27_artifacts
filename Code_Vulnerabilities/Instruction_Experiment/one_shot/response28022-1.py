def postback(i, user, tval):
    """Post a response based on input `i`, similar to a switch/case."""
    result = {
        1: lambda: api.PostDirectMessage(user, 'Trebuie sa-mi spui si marca pe care o cauti'),
        2: lambda: postmarket(user, tval),
        3: lambda: api.PostDirectMessage(user, f'Imi pare rau, dar nu stiu unde poti gasi aceste tipuri de smantana: {tval}')
    }
    action = result.get(i)
    return action() if action else None
