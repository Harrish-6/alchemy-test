                        f
r
o
m
 
f
l
a
s
k
 
i
m
p
o
r
t
 
F
l
a
s
k
,
 
r
e
q
u
e
s
t
,
 
j
s
o
n
i
f
y
,
 
r
e
n
d
e
r
_
t
e
m
p
l
a
t
e


f
r
o
m
 
f
l
a
s
k
_
c
o
r
s
 
i
m
p
o
r
t
 
C
O
R
S


f
r
o
m
 
l
o
a
n
_
b
u
s
i
n
e
s
s
_
l
o
g
i
c
 
i
m
p
o
r
t
 
L
o
a
n
B
u
s
i
n
e
s
s
L
o
g
i
c
C
o
n
t
r
o
l
l
e
r


f
r
o
m
 
d
a
t
e
t
i
m
e
 
i
m
p
o
r
t
 
d
a
t
e
t
i
m
e




a
p
p
 
=
 
F
l
a
s
k
(
_
_
n
a
m
e
_
_
)


C
O
R
S
(
a
p
p
)




l
o
a
n
_
c
o
n
t
r
o
l
l
e
r
 
=
 
L
o
a
n
B
u
s
i
n
e
s
s
L
o
g
i
c
C
o
n
t
r
o
l
l
e
r
(
)




@
a
p
p
.
r
o
u
t
e
(
'
/
'
)


d
e
f
 
i
n
d
e
x
(
)
:


 
 
 
 
r
e
t
u
r
n
 
r
e
n
d
e
r
_
t
e
m
p
l
a
t
e
(
'
i
n
d
e
x
.
h
t
m
l
'
)




@
a
p
p
.
r
o
u
t
e
(
'
/
p
r
o
c
e
s
s
_
l
o
a
n
'
,
 
m
e
t
h
o
d
s
=
[
'
P
O
S
T
'
]
)


d
e
f
 
p
r
o
c
e
s
s
_
l
o
a
n
(
)
:


 
 
 
 
t
r
y
:


 
 
 
 
 
 
 
 
d
a
t
a
 
=
 
r
e
q
u
e
s
t
.
j
s
o
n


 
 
 
 
 
 
 
 
#
 
C
o
n
v
e
r
t
 
d
o
b
 
s
t
r
i
n
g
 
t
o
 
d
a
t
e
t
i
m
e


 
 
 
 
 
 
 
 
d
a
t
a
[
'
d
o
b
'
]
 
=
 
d
a
t
e
t
i
m
e
.
s
t
r
p
t
i
m
e
(
d
a
t
a
[
'
d
o
b
'
]
,
 
'
%
Y
-
%
m
-
%
d
'
)
.
d
a
t
e
(
)


 
 
 
 
 
 
 
 


 
 
 
 
 
 
 
 
#
 
C
o
n
v
e
r
t
 
a
n
n
u
a
l
 
i
n
c
o
m
e
 
t
o
 
m
o
n
t
h
l
y


 
 
 
 
 
 
 
 
d
a
t
a
[
'
m
o
n
t
h
l
y
_
i
n
c
o
m
e
'
]
 
=
 
d
a
t
a
.
g
e
t
(
'
i
n
c
o
m
e
'
,
 
0
)
 
/
 
1
2


 
 
 
 
 
 
 
 
d
a
t
a
[
'
r
e
q
u
e
s
t
e
d
_
l
o
a
n
_
a
m
o
u
n
t
'
]
 
=
 
d
a
t
a
.
g
e
t
(
'
l
o
a
n
A
m
o
u
n
t
'
,
 
0
)


 
 
 
 
 
 
 
 
d
a
t
a
[
'
l
o
a
n
_
t
e
n
u
r
e
'
]
 
=
 
2
4
0
 
 
#
 
D
e
f
a
u
l
t
 
2
0
 
y
e
a
r
s




 
 
 
 
 
 
 
 
r
e
s
u
l
t
 
=
 
l
o
a
n
_
c
o
n
t
r
o
l
l
e
r
.
p
r
o
c
e
s
s
_
l
o
a
n
_
a
p
p
l
i
c
a
t
i
o
n
(
d
a
t
a
)


 
 
 
 
 
 
 
 
r
e
t
u
r
n
 
j
s
o
n
i
f
y
(
r
e
s
u
l
t
)
,
 
2
0
0


 
 
 
 
e
x
c
e
p
t
 
E
x
c
e
p
t
i
o
n
 
a
s
 
e
:


 
 
 
 
 
 
 
 
r
e
t
u
r
n
 
j
s
o
n
i
f
y
(
{


 
 
 
 
 
 
 
 
 
 
 
 
'
a
p
p
r
o
v
a
l
_
s
t
a
t
u
s
'
:
 
F
a
l
s
e
,


 
 
 
 
 
 
 
 
 
 
 
 
'
m
e
s
s
a
g
e
'
:
 
f
'
E
r
r
o
r
 
p
r
o
c
e
s
s
i
n
g
 
l
o
a
n
:
 
{
s
t
r
(
e
)
}
'


 
 
 
 
 
 
 
 
}
)
,
 
4
0
0




i
f
 
_
_
n
a
m
e
_
_
 
=
=
 
'
_
_
m
a
i
n
_
_
'
:


 
 
 
 
a
p
p
.
r
u
n
(
d
e
b
u
g
=
T
r
u
e
)

                        EOF
                        
