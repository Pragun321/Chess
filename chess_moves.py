def P(board,r,c,team,moves,attack_move):
    if team=='W':
        if r==6 and board[r-2][c].team=='':
            moves.append([r-2,c])
        if r-1>=0 and board[r-1][c].team=='':
            moves.append([r-1,c])
        if (r-1>=0) and (c+1<8 and (board[r-1][c+1].team!=team and board[r-1][c+1].team!='')):
            attack_move.append([r-1,c+1])
        if (r-1>=0) and (c-1>=0 and (board[r-1][c-1].team!=team and board[r-1][c-1].team!='')):
            attack_move.append([r-1,c-1])
    else:
        if r==1 and board[r+2][c].team=='':
            moves.append([r+2,c])
        if r+1<8 and board[r+1][c].team=='':
            moves.append([r+1,c])
        if (r+1<8 and c+1<8) and (board[r+1][c+1].team!=team and board[r+1][c+1].team!=''):
            attack_move.append([r+1,c+1])
        if (r+1<8 and c-1>=0) and (board[r+1][c-1].team!=team and board[r+1][c-1].team!=''):
            attack_move.append([r+1,c-1])
def R(board,r,c,team,moves,attack_move):
    i=1
    while r+i<8 and board[r+i][c].team!=team:
        if board[r+i][c].team!='':
            attack_move.append([r+i,c])
            break
        moves.append([r+i,c])
        i+=1
    i=1
    while r-i>=0 and board[r-i][c].team!=team:
        if board[r-i][c].team!='':
            attack_move.append([r-i,c])
            break
        moves.append([r-i,c])
        i+=1
    i=1
    while c+i<8 and board[r][c+i].team!=team:
        if board[r][c+i].team!='':
            attack_move.append([r,c+i])
            break
        moves.append([r,c+i])
        i+=1
    i=1
    while c-i>=0 and board[r][c-i].team!=team:
        if board[r][c-i].team!='':
            attack_move.append([r,c-i])
            break
        moves.append([r,c-i])
        i+=1
def B(board,r,c,team,moves,attack_move):
    i=1
    while (r+i<8 and c+i<8) and board[r+i][c+i].team!=team:
        if(board[r+i][c+i]).team!='':
            attack_move.append([r+i,c+i])
            break
        moves.append([r+i,c+i])
        i+=1
    i=1
    while (r-i>=0 and c+i<8) and board[r-i][c+i].team!=team:
        if(board[r-i][c+i]).team!='':
            attack_move.append([r-i,c+i])
            break
        moves.append([r-i,c+i])
        i+=1
    i=1
    while (r+i<8 and c-i>=0) and board[r+i][c-i].team!=team:
        if(board[r+i][c-i]).team!='':
            attack_move.append([r+i,c-i])
            break
        moves.append([r+i,c-i])
        i+=1
    i=1
    while (r-i>=0 and c-i>=0) and board[r-i][c-i].team!=team:
        if(board[r-i][c-i]).team!='':
            attack_move.append([r-i,c-i])
            break
        moves.append([r-i,c-i])
        i+=1
def Q(board,r,c,team,moves,attack_move):
    B(board,r,c,team,moves,attack_move)
    R(board,r,c,team,moves,attack_move)
def K(board,r,c,team,moves,attack_move):
    dir=[[1,1],[1,0],[1,-1],[0,-1],[-1,-1],[-1,0],[-1,1],[0,1]]
    for [x,y] in dir:
        if (0<=r+x<8 and 0<=c+y<8) and board[r+x][c+y].team!=team:
            if not check(board,'B' if team=='W' else 'W',[],True,r+x,c+y):
                if board[r+x][c+y].team!='':
                    attack_move.append([r+x,c+y])
                else:
                    moves.append([r+x,c+y])
def N(board,r,c,team,moves,attack_move):
    if r+2<8:
        if c-1>=0 and board[r+2][c-1].team!=team:
            if(board[r+2][c-1].team!=''):
                attack_move.append([r+2,c-1])
            else:
                moves.append([r+2,c-1])
        if c+1<8 and board[r+2][c+1].team!=team:
            if(board[r+2][c+1].team!=''):
                attack_move.append([r+2,c+1])
            else:
                moves.append([r+2,c+1])
    if r-2>=0:
        if c-1>=0 and board[r-2][c-1].team!=team:
            if(board[r-2][c-1].team!=''):
                attack_move.append([r-2,c-1])
            else:
                moves.append([r-2,c-1])
        if c+1<8 and board[r-2][c+1].team!=team:
            if(board[r-2][c+1].team!=''):
                attack_move.append([r-2,c+1])
            else:
                moves.append([r-2,c+1])
    if c+2<8:
        if r-1>=0 and board[r-1][c+2].team!=team:
            if(board[r-1][c+2].team!=''):
                attack_move.append([r-1,c+2])
            else:
                moves.append([r-1,c+2])
        if r+1<8 and board[r+1][c+2].team!=team:
            if(board[r+1][c+2].team!=''):
                attack_move.append([r+1,c+2])
            else:
                moves.append([r+1,c+2])
    if c-2>=0:
        if r-1>=0 and board[r-1][c-2].team!=team:
            if(board[r-1][c-2].team!=''):
                attack_move.append([r-1,c-2])
            else:
                moves.append([r-1,c-2])
        if r+1<8 and board[r+1][c-2].team!=team:
            if(board[r+1][c-2].team!=''):
                attack_move.append([r+1,c-2])
            else:
                moves.append([r+1,c-2])
def check(board,team,lis,given=False,r=8,c=8):
    check=False
    if not given:
        if team=='W':
            for r in range(8):
                for c in range(8):
                    if board[r][c].text[:2]=='BK':
                        lis[0],lis[1]=r,c
                        break
        else:
            for r in range(8):
                for c in range(8):
                    if board[r][c].text[:2]=='WK':
                        lis[0],lis[1]=r,c
                        break
        r,c=lis[0],lis[1]
    delta=[[2,1],[2,-1],[-2,1],[-2,-1],[1,2],[1,-2],[-1,2],[-1,-2]]
    for [x,y] in delta:
        if (0<=r+x<8 and 0<=c+y<8) and (board[r+x][c+y].team==team):
            if board[r+x][c+y].piece=='N':
                check=True
                break
    diag=[[1,1],[1,-1],[-1,-1],[-1,1]]
    straight=[[1,0],[0,1],[-1,0],[0,-1]]
    for [x,y] in diag:
        if check:
            break
        i=1
        while 0<=r+i*x<8 and 0<=c+i*y<8:
            if board[r+i*x][c+i*y].team!='' and board[r+i*x][c+i*y].team!=team and board[r+i*x][c+i*y].piece!='K':
                break
            if board[r+i*x][c+i*y].team==team:
                if board[r+i*x][c+i*y].piece=='Q' or board[r+i*x][c+i*y].piece=='B':
                    check=True
                    break
            i+=1
    for [x,y] in straight:
        if check:
            break
        i=1
        while 0<=r+i*x<8 and 0<=c+i*y<8:
            if board[r+i*x][c+i*y].team!='' and board[r+i*x][c+i*y].team!=team and board[r+i*x][c+i*y].piece!='K':
                break
            if board[r+i*x][c+i*y].team==team:
                if board[r+i*x][c+i*y].piece=='Q' or board[r+i*x][c+i*y].piece=='R':
                    check=True
                    break
            i+=1
    return check
def ischeck(board,team,is_check,checks):
    lis=[-1,-1]
    prev=is_check['W']
    is_check['W']=check(board,'B',lis)
    board[lis[0]][lis[1]].tcol=(255,0,0) if is_check['W'] else (255,255,255)
    if is_check['W'] and prev==False:
        checks.play()
    prev=is_check['B']
    is_check['B']=check(board,'W',lis)
    board[lis[0]][lis[1]].tcol=(255,0,0) if is_check['B'] else (0,0,0)
    if is_check['B'] and prev==False:
        checks.play()
    return is_check
