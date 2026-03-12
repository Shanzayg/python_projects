name =input('type your name:')
print('welcome', name,'!')

print('your plane crashed. but you survived by falling on the branches and cushion of leaves , but you still have some injuries')

answer = input('choose one option: wait here or find a way out: ')
if answer == 'wait':
    print('you waited for hours. but now you are hungry and cold. and no sign of rescue came.')
elif answer == 'find a way out':
    print('you survey the surroundings.And found two types of mushrooms but one of them are poisonous and others are safe to eat . choose wisely.')
    answer = input('choose between autumn skullcap or morel: ')
    if answer == 'autumn skullcap':
        print('you are dead. the mushroom was poisonous. did not you get the hint `skullcap`')
    elif answer == 'morel':
        print('you survived. han got lucky.')
        answer = input('now moving forward choose left path or the right path.type left/right: ')
        if answer == 'left':
            print('you are lost')
        elif answer == 'right':
            print('you found a river. now you can choose to cross it by swimming or walk near the bank until you find a way out')
            answer = input('chhose between walk /swim: ')
            if answer == 'swim':
                print('alligators ate you')
            elif answer == 'walk':
                print('you found a abandoned hut')
            else:
                print('your answer is invalid.')

        else:
                print('you answer is invalid . you lost.')
    else:
        print('you dont know how to play the game . learn it first then bother me . you think i dont have anything to do')
else:
    print('you answer is invalid . you lost.')