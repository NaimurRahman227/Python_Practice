N = int(input())
y_vote = 0
n_vote = 0
for i in range(N):
    vote = input()
    if vote == 'YES':
        y_vote += 1
        
    elif vote == 'NO':
        n_vote += 1
if y_vote >= n_vote :
    print('ACCEPT')
else:
    print('REJECT')