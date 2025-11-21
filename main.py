                        i
m
p
o
r
t
 
j
a
v
a
.
u
t
i
l
.
*
;


i
m
p
o
r
t
 
j
a
v
a
.
t
i
m
e
.
*
;


i
m
p
o
r
t
 
j
a
v
a
.
i
o
.
*
;


i
m
p
o
r
t
 
j
a
v
a
.
s
q
l
.
*
;


i
m
p
o
r
t
 
j
a
v
a
x
.
w
s
.
r
s
.
*
;


i
m
p
o
r
t
 
o
r
g
.
s
p
r
i
n
g
f
r
a
m
e
w
o
r
k
.
w
e
b
.
b
i
n
d
.
a
n
n
o
t
a
t
i
o
n
.
*
;


i
m
p
o
r
t
 
o
r
g
.
s
p
r
i
n
g
f
r
a
m
e
w
o
r
k
.
s
t
e
r
e
o
t
y
p
e
.
*
;


i
m
p
o
r
t
 
o
r
g
.
s
p
r
i
n
g
f
r
a
m
e
w
o
r
k
.
b
e
a
n
s
.
f
a
c
t
o
r
y
.
a
n
n
o
t
a
t
i
o
n
.
*
;


i
m
p
o
r
t
 
o
r
g
.
s
l
f
4
j
.
L
o
g
g
e
r
;


i
m
p
o
r
t
 
o
r
g
.
s
l
f
4
j
.
L
o
g
g
e
r
F
a
c
t
o
r
y
;


i
m
p
o
r
t
 
c
o
m
.
f
a
s
t
e
r
x
m
l
.
j
a
c
k
s
o
n
.
d
a
t
a
b
i
n
d
.
O
b
j
e
c
t
M
a
p
p
e
r
;




@
R
e
s
t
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


@
R
e
q
u
e
s
t
M
a
p
p
i
n
g
(
"
/
a
p
i
/
d
a
s
h
b
o
a
r
d
"
)


p
u
b
l
i
c
 
c
l
a
s
s
 
D
a
s
h
b
o
a
r
d
A
n
a
l
y
t
i
c
s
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
 
{


 
 
 
 
p
r
i
v
a
t
e
 
s
t
a
t
i
c
 
f
i
n
a
l
 
L
o
g
g
e
r
 
l
o
g
g
e
r
 
=
 
L
o
g
g
e
r
F
a
c
t
o
r
y
.
g
e
t
L
o
g
g
e
r
(
D
a
s
h
b
o
a
r
d
A
n
a
l
y
t
i
c
s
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
.
c
l
a
s
s
)
;


 
 
 
 
p
r
i
v
a
t
e
 
f
i
n
a
l
 
D
a
s
h
b
o
a
r
d
S
e
r
v
i
c
e
 
d
a
s
h
b
o
a
r
d
S
e
r
v
i
c
e
;


 
 
 
 
p
r
i
v
a
t
e
 
f
i
n
a
l
 
U
s
e
r
A
c
c
e
s
s
V
a
l
i
d
a
t
o
r
 
a
c
c
e
s
s
V
a
l
i
d
a
t
o
r
;


 
 
 
 
p
r
i
v
a
t
e
 
f
i
n
a
l
 
D
a
t
a
C
a
c
h
e
M
a
n
a
g
e
r
 
c
a
c
h
e
M
a
n
a
g
e
r
;


 
 
 
 
p
r
i
v
a
t
e
 
f
i
n
a
l
 
M
e
t
r
i
c
s
C
a
l
c
u
l
a
t
o
r
 
m
e
t
r
i
c
s
C
a
l
c
u
l
a
t
o
r
;




 
 
 
 
@
A
u
t
o
w
i
r
e
d


 
 
 
 
p
u
b
l
i
c
 
D
a
s
h
b
o
a
r
d
A
n
a
l
y
t
i
c
s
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


 
 
 
 
 
 
 
 
D
a
s
h
b
o
a
r
d
S
e
r
v
i
c
e
 
d
a
s
h
b
o
a
r
d
S
e
r
v
i
c
e
,


 
 
 
 
 
 
 
 
U
s
e
r
A
c
c
e
s
s
V
a
l
i
d
a
t
o
r
 
a
c
c
e
s
s
V
a
l
i
d
a
t
o
r
,


 
 
 
 
 
 
 
 
D
a
t
a
C
a
c
h
e
M
a
n
a
g
e
r
 
c
a
c
h
e
M
a
n
a
g
e
r
,


 
 
 
 
 
 
 
 
M
e
t
r
i
c
s
C
a
l
c
u
l
a
t
o
r
 
m
e
t
r
i
c
s
C
a
l
c
u
l
a
t
o
r


 
 
 
 
)
 
{


 
 
 
 
 
 
 
 
t
h
i
s
.
d
a
s
h
b
o
a
r
d
S
e
r
v
i
c
e
 
=
 
d
a
s
h
b
o
a
r
d
S
e
r
v
i
c
e
;


 
 
 
 
 
 
 
 
t
h
i
s
.
a
c
c
e
s
s
V
a
l
i
d
a
t
o
r
 
=
 
a
c
c
e
s
s
V
a
l
i
d
a
t
o
r
;


 
 
 
 
 
 
 
 
t
h
i
s
.
c
a
c
h
e
M
a
n
a
g
e
r
 
=
 
c
a
c
h
e
M
a
n
a
g
e
r
;


 
 
 
 
 
 
 
 
t
h
i
s
.
m
e
t
r
i
c
s
C
a
l
c
u
l
a
t
o
r
 
=
 
m
e
t
r
i
c
s
C
a
l
c
u
l
a
t
o
r
;


 
 
 
 
}




 
 
 
 
@
G
e
t
M
a
p
p
i
n
g
(
"
/
m
e
t
r
i
c
s
"
)


 
 
 
 
p
u
b
l
i
c
 
R
e
s
p
o
n
s
e
E
n
t
i
t
y
<
D
a
s
h
b
o
a
r
d
M
e
t
r
i
c
s
>
 
g
e
t
D
a
s
h
b
o
a
r
d
M
e
t
r
i
c
s
(


 
 
 
 
 
 
 
 
@
R
e
q
u
e
s
t
H
e
a
d
e
r
(
"
A
u
t
h
o
r
i
z
a
t
i
o
n
"
)
 
S
t
r
i
n
g
 
a
u
t
h
T
o
k
e
n
,


 
 
 
 
 
 
 
 
@
R
e
q
u
e
s
t
P
a
r
a
m
(
"
p
e
r
i
o
d
"
)
 
S
t
r
i
n
g
 
p
e
r
i
o
d


 
 
 
 
)
 
{


 
 
 
 
 
 
 
 
t
r
y
 
{


 
 
 
 
 
 
 
 
 
 
 
 
U
s
e
r
C
o
n
t
e
x
t
 
u
s
e
r
C
o
n
t
e
x
t
 
=
 
a
c
c
e
s
s
V
a
l
i
d
a
t
o
r
.
v
a
l
i
d
a
t
e
U
s
e
r
A
c
c
e
s
s
(
a
u
t
h
T
o
k
e
n
)
;


 
 
 
 
 
 
 
 
 
 
 
 


 
 
 
 
 
 
 
 
 
 
 
 
i
f
 
(
!
a
c
c
e
s
s
V
a
l
i
d
a
t
o
r
.
h
a
s
R
e
q
u
i
r
e
d
P
e
r
m
i
s
s
i
o
n
s
(
u
s
e
r
C
o
n
t
e
x
t
,
 
p
e
r
i
o
d
)
)
 
{


 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
t
h
r
o
w
 
n
e
w
 
A
c
c
e
s
s
D
e
n
i
e
d
E
x
c
e
p
t
i
o
n
(
"
I
n
s
u
f
f
i
c
i
e
n
t
 
p
e
r
m
i
s
s
i
o
n
s
"
)
;


 
 
 
 
 
 
 
 
 
 
 
 
}




 
 
 
 
 
 
 
 
 
 
 
 
D
a
s
h
b
o
a
r
d
M
e
t
r
i
c
s
 
c
a
c
h
e
d
M
e
t
r
i
c
s
 
=
 
c
a
c
h
e
M
a
n
a
g
e
r
.
g
e
t
C
a
c
h
e
d
M
e
t
r
i
c
s
(
u
s
e
r
C
o
n
t
e
x
t
,
 
p
e
r
i
o
d
)
;


 
 
 
 
 
 
 
 
 
 
 
 
i
f
 
(
c
a
c
h
e
d
M
e
t
r
i
c
s
 
!
=
 
n
u
l
l
)
 
{


 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
r
e
t
u
r
n
 
R
e
s
p
o
n
s
e
E
n
t
i
t
y
.
o
k
(
c
a
c
h
e
d
M
e
t
r
i
c
s
)
;


 
 
 
 
 
 
 
 
 
 
 
 
}




 
 
 
 
 
 
 
 
 
 
 
 
L
i
s
t
<
D
a
t
a
P
o
i
n
t
>
 
f
i
l
t
e
r
e
d
D
a
t
a
 
=
 
d
a
s
h
b
o
a
r
d
S
e
r
v
i
c
e
.
r
e
t
r
i
e
v
e
F
i
l
t
e
r
e
d
D
a
t
a
(
u
s
e
r
C
o
n
t
e
x
t
,
 
p
e
r
i
o
d
)
;


 
 
 
 
 
 
 
 
 
 
 
 
D
a
s
h
b
o
a
r
d
M
e
t
r
i
c
s
 
c
a
l
c
u
l
a
t
e
d
M
e
t
r
i
c
s
 
=
 
m
e
t
r
i
c
s
C
a
l
c
u
l
a
t
o
r
.
c
a
l
c
u
l
a
t
e
M
e
t
r
i
c
s
(
f
i
l
t
e
r
e
d
D
a
t
a
,
 
p
e
r
i
o
d
)
;


 
 
 
 
 
 
 
 
 
 
 
 


 
 
 
 
 
 
 
 
 
 
 
 
c
a
c
h
e
M
a
n
a
g
e
r
.
c
a
c
h
e
M
e
t
r
i
c
s
(
u
s
e
r
C
o
n
t
e
x
t
,
 
p
e
r
i
o
d
,
 
c
a
l
c
u
l
a
t
e
d
M
e
t
r
i
c
s
)
;


 
 
 
 
 
 
 
 
 
 
 
 


 
 
 
 
 
 
 
 
 
 
 
 
r
e
t
u
r
n
 
R
e
s
p
o
n
s
e
E
n
t
i
t
y
.
o
k
(
c
a
l
c
u
l
a
t
e
d
M
e
t
r
i
c
s
)
;


 
 
 
 
 
 
 
 
}
 
c
a
t
c
h
 
(
E
x
c
e
p
t
i
o
n
 
e
)
 
{


 
 
 
 
 
 
 
 
 
 
 
 
l
o
g
g
e
r
.
e
r
r
o
r
(
"
E
r
r
o
r
 
r
e
t
r
i
e
v
i
n
g
 
d
a
s
h
b
o
a
r
d
 
m
e
t
r
i
c
s
"
,
 
e
)
;


 
 
 
 
 
 
 
 
 
 
 
 
r
e
t
u
r
n
 
R
e
s
p
o
n
s
e
E
n
t
i
t
y
.
s
t
a
t
u
s
(
H
t
t
p
S
t
a
t
u
s
.
I
N
T
E
R
N
A
L
_
S
E
R
V
E
R
_
E
R
R
O
R
)
.
b
u
i
l
d
(
)
;


 
 
 
 
 
 
 
 
}


 
 
 
 
}




 
 
 
 
@
P
o
s
t
M
a
p
p
i
n
g
(
"
/
e
x
p
o
r
t
"
)


 
 
 
 
p
u
b
l
i
c
 
R
e
s
p
o
n
s
e
E
n
t
i
t
y
<
b
y
t
e
[
]
>
 
e
x
p
o
r
t
D
a
s
h
b
o
a
r
d
D
a
t
a
(


 
 
 
 
 
 
 
 
@
R
e
q
u
e
s
t
H
e
a
d
e
r
(
"
A
u
t
h
o
r
i
z
a
t
i
o
n
"
)
 
S
t
r
i
n
g
 
a
u
t
h
T
o
k
e
n
,


 
 
 
 
 
 
 
 
@
R
e
q
u
e
s
t
B
o
d
y
 
E
x
p
o
r
t
R
e
q
u
e
s
t
 
e
x
p
o
r
t
R
e
q
u
e
s
t


 
 
 
 
)
 
{


 
 
 
 
 
 
 
 
t
r
y
 
{


 
 
 
 
 
 
 
 
 
 
 
 
U
s
e
r
C
o
n
t
e
x
t
 
u
s
e
r
C
o
n
t
e
x
t
 
=
 
a
c
c
e
s
s
V
a
l
i
d
a
t
o
r
.
v
a
l
i
d
a
t
e
U
s
e
r
A
c
c
e
s
s
(
a
u
t
h
T
o
k
e
n
)
;


 
 
 
 
 
 
 
 
 
 
 
 


 
 
 
 
 
 
 
 
 
 
 
 
i
f
 
(
!
a
c
c
e
s
s
V
a
l
i
d
a
t
o
r
.
h
a
s
E
x
p
o
r
t
P
e
r
m
i
s
s
i
o
n
s
(
u
s
e
r
C
o
n
t
e
x
t
)
)
 
{


 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
t
h
r
o
w
 
n
e
w
 
A
c
c
e
s
s
D
e
n
i
e
d
E
x
c
e
p
t
i
o
n
(
"
E
x
p
o
r
t
 
n
o
t
 
p
e
r
m
i
t
t
e
d
"
)
;


 
 
 
 
 
 
 
 
 
 
 
 
}




 
 
 
 
 
 
 
 
 
 
 
 
b
y
t
e
[
]
 
e
x
p
o
r
t
e
d
D
a
t
a
 
=
 
d
a
s
h
b
o
a
r
d
S
e
r
v
i
c
e
.
e
x
p
o
r
t
D
a
t
a
(
u
s
e
r
C
o
n
t
e
x
t
,
 
e
x
p
o
r
t
R
e
q
u
e
s
t
)
;


 
 
 
 
 
 
 
 
 
 
 
 


 
 
 
 
 
 
 
 
 
 
 
 
H
t
t
p
H
e
a
d
e
r
s
 
h
e
a
d
e
r
s
 
=
 
n
e
w
 
H
t
t
p
H
e
a
d
e
r
s
(
)
;


 
 
 
 
 
 
 
 
 
 
 
 
h
e
a
d
e
r
s
.
s
e
t
C
o
n
t
e
n
t
T
y
p
e
(
M
e
d
i
a
T
y
p
e
.
p
a
r
s
e
M
e
d
i
a
T
y
p
e
(
e
x
p
o
r
t
R
e
q
u
e
s
t
.
g
e
t
F
o
r
m
a
t
(
)
)
)
;


 
 
 
 
 
 
 
 
 
 
 
 
h
e
a
d
e
r
s
.
s
e
t
C
o
n
t
e
n
t
D
i
s
p
o
s
i
t
i
o
n
(
C
o
n
t
e
n
t
D
i
s
p
o
s
i
t
i
o
n
.
b
u
i
l
d
e
r
(
"
a
t
t
a
c
h
m
e
n
t
"
)


 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
.
f
i
l
e
n
a
m
e
(
"
d
a
s
h
b
o
a
r
d
_
e
x
p
o
r
t
_
"
 
+
 
L
o
c
a
l
D
a
t
e
T
i
m
e
.
n
o
w
(
)
 
+
 
"
.
"
 
+
 
e
x
p
o
r
t
R
e
q
u
e
s
t
.
g
e
t
F
o
r
m
a
t
(
)
)


 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
.
b
u
i
l
d
(
)
)
;




 
 
 
 
 
 
 
 
 
 
 
 
r
e
t
u
r
n
 
R
e
s
p
o
n
s
e
E
n
t
i
t
y
.
o
k
(
)


 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
.
h
e
a
d
e
r
s
(
h
e
a
d
e
r
s
)


 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
.
b
o
d
y
(
e
x
p
o
r
t
e
d
D
a
t
a
)
;


 
 
 
 
 
 
 
 
}
 
c
a
t
c
h
 
(
E
x
c
e
p
t
i
o
n
 
e
)
 
{


 
 
 
 
 
 
 
 
 
 
 
 
l
o
g
g
e
r
.
e
r
r
o
r
(
"
E
r
r
o
r
 
e
x
p
o
r
t
i
n
g
 
d
a
s
h
b
o
a
r
d
 
d
a
t
a
"
,
 
e
)
;


 
 
 
 
 
 
 
 
 
 
 
 
r
e
t
u
r
n
 
R
e
s
p
o
n
s
e
E
n
t
i
t
y
.
s
t
a
t
u
s
(
H
t
t
p
S
t
a
t
u
s
.
I
N
T
E
R
N
A
L
_
S
E
R
V
E
R
_
E
R
R
O
R
)
.
b
u
i
l
d
(
)
;


 
 
 
 
 
 
 
 
}


 
 
 
 
}




 
 
 
 
@
M
e
s
s
a
g
e
M
a
p
p
i
n
g
(
"
/
r
e
a
l
t
i
m
e
-
u
p
d
a
t
e
s
"
)


 
 
 
 
@
S
e
n
d
T
o
(
"
/
t
o
p
i
c
/
d
a
s
h
b
o
a
r
d
-
u
p
d
a
t
e
s
"
)


 
 
 
 
p
u
b
l
i
c
 
D
a
s
h
b
o
a
r
d
U
p
d
a
t
e
 
h
a
n
d
l
e
R
e
a
l
t
i
m
e
U
p
d
a
t
e
s
(
U
s
e
r
C
o
n
t
e
x
t
 
u
s
e
r
C
o
n
t
e
x
t
)
 
{


 
 
 
 
 
 
 
 
t
r
y
 
{


 
 
 
 
 
 
 
 
 
 
 
 
i
f
 
(
!
a
c
c
e
s
s
V
a
l
i
d
a
t
o
r
.
h
a
s
R
e
a
l
t
i
m
e
A
c
c
e
s
s
P
e
r
m
i
s
s
i
o
n
s
(
u
s
e
r
C
o
n
t
e
x
t
)
)
 
{


 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
t
h
r
o
w
 
n
e
w
 
A
c
c
e
s
s
D
e
n
i
e
d
E
x
c
e
p
t
i
o
n
(
"
R
e
a
l
t
i
m
e
 
a
c
c
e
s
s
 
n
o
t
 
p
e
r
m
i
t
t
e
d
"
)
;


 
 
 
 
 
 
 
 
 
 
 
 
}




 
 
 
 
 
 
 
 
 
 
 
 
D
a
s
h
b
o
a
r
d
U
p
d
a
t
e
 
u
p
d
a
t
e
 
=
 
d
a
s
h
b
o
a
r
d
S
e
r
v
i
c
e
.
g
e
n
e
r
a
t
e
R
e
a
l
t
i
m
e
U
p
d
a
t
e
(
u
s
e
r
C
o
n
t
e
x
t
)
;


 
 
 
 
 
 
 
 
 
 
 
 
r
e
t
u
r
n
 
u
p
d
a
t
e
;


 
 
 
 
 
 
 
 
}
 
c
a
t
c
h
 
(
E
x
c
e
p
t
i
o
n
 
e
)
 
{


 
 
 
 
 
 
 
 
 
 
 
 
l
o
g
g
e
r
.
e
r
r
o
r
(
"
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
 
r
e
a
l
t
i
m
e
 
d
a
s
h
b
o
a
r
d
 
u
p
d
a
t
e
"
,
 
e
)
;


 
 
 
 
 
 
 
 
 
 
 
 
t
h
r
o
w
 
n
e
w
 
R
u
n
t
i
m
e
E
x
c
e
p
t
i
o
n
(
"
R
e
a
l
t
i
m
e
 
u
p
d
a
t
e
 
f
a
i
l
e
d
"
)
;


 
 
 
 
 
 
 
 
}


 
 
 
 
}


}




c
l
a
s
s
 
D
a
s
h
b
o
a
r
d
S
e
r
v
i
c
e
 
{


 
 
 
 
p
u
b
l
i
c
 
L
i
s
t
<
D
a
t
a
P
o
i
n
t
>
 
r
e
t
r
i
e
v
e
F
i
l
t
e
r
e
d
D
a
t
a
(
U
s
e
r
C
o
n
t
e
x
t
 
u
s
e
r
C
o
n
t
e
x
t
,
 
S
t
r
i
n
g
 
p
e
r
i
o
d
)
 
{


 
 
 
 
 
 
 
 
/
/
 
I
m
p
l
e
m
e
n
t
a
t
i
o
n
 
o
f
 
d
a
t
a
 
r
e
t
r
i
e
v
a
l
 
a
n
d
 
f
i
l
t
e
r
i
n
g


 
 
 
 
}




 
 
 
 
p
u
b
l
i
c
 
b
y
t
e
[
]
 
e
x
p
o
r
t
D
a
t
a
(
U
s
e
r
C
o
n
t
e
x
t
 
u
s
e
r
C
o
n
t
e
x
t
,
 
E
x
p
o
r
t
R
e
q
u
e
s
t
 
e
x
p
o
r
t
R
e
q
u
e
s
t
)
 
{


 
 
 
 
 
 
 
 
/
/
 
I
m
p
l
e
m
e
n
t
a
t
i
o
n
 
o
f
 
d
a
t
a
 
e
x
p
o
r
t
 
l
o
g
i
c


 
 
 
 
}




 
 
 
 
p
u
b
l
i
c
 
D
a
s
h
b
o
a
r
d
U
p
d
a
t
e
 
g
e
n
e
r
a
t
e
R
e
a
l
t
i
m
e
U
p
d
a
t
e
(
U
s
e
r
C
o
n
t
e
x
t
 
u
s
e
r
C
o
n
t
e
x
t
)
 
{


 
 
 
 
 
 
 
 
/
/
 
I
m
p
l
e
m
e
n
t
a
t
i
o
n
 
o
f
 
r
e
a
l
t
i
m
e
 
u
p
d
a
t
e
 
g
e
n
e
r
a
t
i
o
n


 
 
 
 
}


}




c
l
a
s
s
 
U
s
e
r
A
c
c
e
s
s
V
a
l
i
d
a
t
o
r
 
{


 
 
 
 
p
u
b
l
i
c
 
U
s
e
r
C
o
n
t
e
x
t
 
v
a
l
i
d
a
t
e
U
s
e
r
A
c
c
e
s
s
(
S
t
r
i
n
g
 
a
u
t
h
T
o
k
e
n
)
 
{


 
 
 
 
 
 
 
 
/
/
 
I
m
p
l
e
m
e
n
t
a
t
i
o
n
 
o
f
 
u
s
e
r
 
a
u
t
h
e
n
t
i
c
a
t
i
o
n
 
a
n
d
 
c
o
n
t
e
x
t
 
c
r
e
a
t
i
o
n


 
 
 
 
}




 
 
 
 
p
u
b
l
i
c
 
b
o
o
l
e
a
n
 
h
a
s
R
e
q
u
i
r
e
d
P
e
r
m
i
s
s
i
o
n
s
(
U
s
e
r
C
o
n
t
e
x
t
 
u
s
e
r
C
o
n
t
e
x
t
,
 
S
t
r
i
n
g
 
p
e
r
i
o
d
)
 
{


 
 
 
 
 
 
 
 
/
/
 
P
e
r
m
i
s
s
i
o
n
 
v
a
l
i
d
a
t
i
o
n
 
l
o
g
i
c


 
 
 
 
}




 
 
 
 
p
u
b
l
i
c
 
b
o
o
l
e
a
n
 
h
a
s
E
x
p
o
r
t
P
e
r
m
i
s
s
i
o
n
s
(
U
s
e
r
C
o
n
t
e
x
t
 
u
s
e
r
C
o
n
t
e
x
t
)
 
{


 
 
 
 
 
 
 
 
/
/
 
E
x
p
o
r
t
 
p
e
r
m
i
s
s
i
o
n
 
v
a
l
i
d
a
t
i
o
n


 
 
 
 
}




 
 
 
 
p
u
b
l
i
c
 
b
o
o
l
e
a
n
 
h
a
s
R
e
a
l
t
i
m
e
A
c
c
e
s
s
P
e
r
m
i
s
s
i
o
n
s
(
U
s
e
r
C
o
n
t
e
x
t
 
u
s
e
r
C
o
n
t
e
x
t
)
 
{


 
 
 
 
 
 
 
 
/
/
 
R
e
a
l
t
i
m
e
 
a
c
c
e
s
s
 
p
e
r
m
i
s
s
i
o
n
 
v
a
l
i
d
a
t
i
o
n


 
 
 
 
}


}




c
l
a
s
s
 
D
a
t
a
C
a
c
h
e
M
a
n
a
g
e
r
 
{


 
 
 
 
p
u
b
l
i
c
 
D
a
s
h
b
o
a
r
d
M
e
t
r
i
c
s
 
g
e
t
C
a
c
h
e
d
M
e
t
r
i
c
s
(
U
s
e
r
C
o
n
t
e
x
t
 
u
s
e
r
C
o
n
t
e
x
t
,
 
S
t
r
i
n
g
 
p
e
r
i
o
d
)
 
{


 
 
 
 
 
 
 
 
/
/
 
C
a
c
h
e
 
r
e
t
r
i
e
v
a
l
 
l
o
g
i
c


 
 
 
 
}




 
 
 
 
p
u
b
l
i
c
 
v
o
i
d
 
c
a
c
h
e
M
e
t
r
i
c
s
(
U
s
e
r
C
o
n
t
e
x
t
 
u
s
e
r
C
o
n
t
e
x
t
,
 
S
t
r
i
n
g
 
p
e
r
i
o
d
,
 
D
a
s
h
b
o
a
r
d
M
e
t
r
i
c
s
 
m
e
t
r
i
c
s
)
 
{


 
 
 
 
 
 
 
 
/
/
 
C
a
c
h
e
 
s
t
o
r
a
g
e
 
l
o
g
i
c


 
 
 
 
}


}




c
l
a
s
s
 
M
e
t
r
i
c
s
C
a
l
c
u
l
a
t
o
r
 
{


 
 
 
 
p
u
b
l
i
c
 
D
a
s
h
b
o
a
r
d
M
e
t
r
i
c
s
 
c
a
l
c
u
l
a
t
e
M
e
t
r
i
c
s
(
L
i
s
t
<
D
a
t
a
P
o
i
n
t
>
 
f
i
l
t
e
r
e
d
D
a
t
a
,
 
S
t
r
i
n
g
 
p
e
r
i
o
d
)
 
{


 
 
 
 
 
 
 
 
/
/
 
M
e
t
r
i
c
s
 
c
a
l
c
u
l
a
t
i
o
n
 
u
s
i
n
g
 
w
e
i
g
h
t
e
d
 
a
v
e
r
a
g
e
s


 
 
 
 
}


}




c
l
a
s
s
 
U
s
e
r
C
o
n
t
e
x
t
 
{


 
 
 
 
p
r
i
v
a
t
e
 
S
t
r
i
n
g
 
u
s
e
r
I
d
;


 
 
 
 
p
r
i
v
a
t
e
 
L
i
s
t
<
S
t
r
i
n
g
>
 
r
o
l
e
s
;


 
 
 
 
/
/
 
A
d
d
i
t
i
o
n
a
l
 
u
s
e
r
 
c
o
n
t
e
x
t
 
p
r
o
p
e
r
t
i
e
s


}




c
l
a
s
s
 
D
a
s
h
b
o
a
r
d
M
e
t
r
i
c
s
 
{


 
 
 
 
p
r
i
v
a
t
e
 
M
a
p
<
S
t
r
i
n
g
,
 
O
b
j
e
c
t
>
 
m
e
t
r
i
c
s
;


 
 
 
 
/
/
 
M
e
t
r
i
c
s
 
d
a
t
a
 
s
t
r
u
c
t
u
r
e


}




c
l
a
s
s
 
D
a
t
a
P
o
i
n
t
 
{


 
 
 
 
p
r
i
v
a
t
e
 
L
o
c
a
l
D
a
t
e
T
i
m
e
 
t
i
m
e
s
t
a
m
p
;


 
 
 
 
p
r
i
v
a
t
e
 
M
a
p
<
S
t
r
i
n
g
,
 
O
b
j
e
c
t
>
 
d
a
t
a
;


 
 
 
 
/
/
 
D
a
t
a
 
p
o
i
n
t
 
s
t
r
u
c
t
u
r
e


}




c
l
a
s
s
 
E
x
p
o
r
t
R
e
q
u
e
s
t
 
{


 
 
 
 
p
r
i
v
a
t
e
 
S
t
r
i
n
g
 
f
o
r
m
a
t
;


 
 
 
 
p
r
i
v
a
t
e
 
L
i
s
t
<
S
t
r
i
n
g
>
 
s
e
l
e
c
t
e
d
M
e
t
r
i
c
s
;


 
 
 
 
/
/
 
E
x
p
o
r
t
 
r
e
q
u
e
s
t
 
d
e
t
a
i
l
s


}




c
l
a
s
s
 
D
a
s
h
b
o
a
r
d
U
p
d
a
t
e
 
{


 
 
 
 
p
r
i
v
a
t
e
 
L
i
s
t
<
D
a
t
a
P
o
i
n
t
>
 
r
e
a
l
t
i
m
e
D
a
t
a
;


 
 
 
 
/
/
 
R
e
a
l
t
i
m
e
 
u
p
d
a
t
e
 
s
t
r
u
c
t
u
r
e


}




c
l
a
s
s
 
A
c
c
e
s
s
D
e
n
i
e
d
E
x
c
e
p
t
i
o
n
 
e
x
t
e
n
d
s
 
R
u
n
t
i
m
e
E
x
c
e
p
t
i
o
n
 
{


 
 
 
 
p
u
b
l
i
c
 
A
c
c
e
s
s
D
e
n
i
e
d
E
x
c
e
p
t
i
o
n
(
S
t
r
i
n
g
 
m
e
s
s
a
g
e
)
 
{


 
 
 
 
 
 
 
 
s
u
p
e
r
(
m
e
s
s
a
g
e
)
;


 
 
 
 
}


}

                        EOF
                        
