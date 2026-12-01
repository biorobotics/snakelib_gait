
# An Excerpt from _Biologically Inspired Robots: Snake-Like Locomotors and Manipulators_

This is taken from 

Shigeo Hirose. 1993. _Biologically Inspired Robots: Serpentile Locomotors and Manipulators_. Oxford University Press, Inc., USA.

Which has become increasingly hard to find. If you are looking for a copy, the CMU engineering library has one. This excerpt concerns only the derivation of the serpenoid curve. The rest of the book is filled with really cool details about real snakes, backbone forces and torques, and several unique snake robot mechanisms.

All code used to generate figures can be found in [Hirose_figures.py](Hirose_figures.py)

## Nomenclature

This is a subset of the nomenclature used in the book.

| Variable | Definition|
| :---: | :--- |
| $i$   | Index number of joint |
| $l$   | Curve length over a quarter cycle |
| $L$   | Overall length of ACM body |
| $s$   | Distance along axis of ACM body |
| $x(s)$ | x-coordinate of an arbitrary point $\mathrm{Q}$ on the body axis measured from point $\mathrm{O}$|
| $y(s)$ | y-coordinate of an arbitrary point $\mathrm{Q}$ on the body axis measured from point $\mathrm{O}$|
| $J_i$   | Joint number $i$ |
|$\mathrm{O}$, $\mathrm{P}$| Points on body axis at zero and maximum amplitude, respectively |
| $J_n(\alpha)$   | Bessel function of the first kind |
| $C(s) \\ S(s)$| Fresnel's Integrals |
| $\alpha$ | Winding angle |
| $\alpha_s$ | Angle formed at distance $s$ from point $\mathrm{O}$ beween body axis and direction of travel|
| $\theta_i$ | Angle at joint $J_i$ between adjacent links |
| $\theta(s)$ | Distribution of bending angle along body axis |
| $\delta s$ | Length of line element or of link |
| $\rho_i$ | Curvature at joint $J_i$ |
| $\rho(s)$ | Curvature distribution along body axis |

# **3** The morphology of creeping movements

## 3.1 Introduction

Animals behave in accordance with their environment, their physiological needs, and so on, displaying various modes of movement in the process. For this reason, their shapes at the time of these movements are by no means uniform. However, when they move through a uniform, prearranged environment under certain set conditions, there are many instances in which they display a regular rhythm and form springing naturally from certain standard modes of movement. These kinds of movement, and especially these forms adopted, are an important primary factor on which ergonomic movement analysis is based, and at the same time can be considered knowledge necessary for the design of artificial locomotive machines which apply the locomotive principles of those animals. In this chapter, I shall seek to discover the above-mentioned standard movement forms for the creeping movements which are the typical locomotive movements shown by the snake, the ACM's model organism. I shall examine how adequately the periodic function that I have called the serpenoid curve describes physiologically the snake's creeping form, using animal experiments with *Elaphe quadrivirgata*, a typical snake to be seen in Japan.

## 3.2 Physiological considerations on the curves of crawling and gliding forms

There have in the past been various discussions of the curves of gliding forms during creeping motions. Considering creeping movements on land and through water, N. Rashevsky thought that they approximated to a triangular waves, while J. Gray and G. Taylor saw them as resembling sine curves. Again, H. Hertel suggested that gliding curves might be approximated by a curve called a 'meander', composed of sine functions in the $x$- and $y$- directions. However, these proposed curves are chiefly presented as one possibility premise for mechanical analysis of creeping movements, and while they do to some extent bear a resemblance to the gliding form of an actual snake, their physiological basis has not been considered. Accordingly, I intend here to try to describe a curve of body shape which is valid from the point of view of motor physiology, paying attention mainly to the contraction mechanisms of antagonistic muscles during creeping motion.

The body of a snake consists of 200-400 vertebrae which are connected by
joints, and muscular-skeletal linkages which produce right-left winding motions by means of antagonistic muscles attached around the joints. Thus the curvature of the curves which this body performs can be thought of as being in proportion to the extent of contraction of the muscles, in cases where the range of movement of the single-joint units is small (actually about $\pm4^\circ$ at most). Accordingly, when we think of the snake as gliding, while adopting several body shapes such as those in Fig. 3.1, we can consider body-shape curve (a) as corresponding to the extent of muscle contraction (b) along body distance s. Moreover, at the same time that this distribution of muscular contraction shows the spatial distribution of muscle groups along the body, we can also consider it as the change in terms of time which one muscle displays, when the snake is gliding at constant speed.

![3.1](Hirose_3_1.svg)

Let us examine Fig. 3.1 from such a standpoint. First, when we consider the
gliding form as a triangular wave or as an arc, as in cases (1) and (2) of Fig. 3.1, the muscles perform pulse-like or step-like contraction and relaxation motions each half-cycle. If we consider the gliding form as a sine wave, the contractions of the muscles during gliding show complex changes with inflection points at intervals $\mathrm{OP}$ (or $\mathrm{PO}$) as shown in case (3)(b). If the form is a sine wave, the rate of change is the differential of a sine curve, and can be considered as a cosine wave. However, this holds only for differentiation along the $x$-axis, the absolute system of coordinates. When we take the rate of change with respect to the system of coordinates along curve $s$, this type of distorted curve as shown in (3)(b) of Fig. 3.1 results.

From the above, the three postulated curves hitherto advocated can all be
considered unnatural when we examine the motor structure of the muscles. In
other words, with a triangular wave or an arc the rate of change of the con-
tracting and relaxing movements of the muscles becomes discontinuous, whilst
in order to adopt the sine wave pattern a rather complex muscular contraction
movement becomes necessary. It is difficult to conceive of this kind of muscular contraction movement in connection with creeping movements which display smooth motion, whether we consider the muscular characteristics or the motor neural system.

![3.2](Hirose_3_2.svg)

Professor Umetani of Tokyo Institute of Technology has already proposed the following type of approximation curve as one which remedies the deficiencies of previous views. This is a curve into which the body may be considered as forming itself when the antagonistic muscles repeat contracting and relaxing motions alternately every half-cycle (interval $\mathrm{POP}$), and at a uniform speed, during steady gliding movement. Figure 3.2(a) shows the muscular contraction movements then. The half-cycle of this curve, in other words the type of curve whose rate of change of curvature over its length is constant, corresponds to the widely known 'clothoid spiral' \[Cornu's spiral\]. The clothoid spiral has been applied in recent years in the design of highway curvature. If a highway is curved as such a spiral, a driver rotates the steering wheel at a constant rate while passing through the curve. The $x$-coordinates $C(s)$ and $y$-coordinates $S(s)$ of the clothoid spiral can be expressed with curve length s as a parameter, by using Fresnel's integrals as follows (the curve configuration is shown in Fig. 3.3):

```math
\left.
\begin{aligned}
S(s) &= \int_0^s \sin\left(\frac{\pi}{2} \cdot t^2\right) dt\\
C(s) &= \int_0^s \cos\left(\frac{\pi}{2} \cdot t^2\right) dt
\end{aligned}
\right\} \qquad\text{(3.2)}
```

The postulated curve is a composite curve made up of the clothoid spiral expressed by eqn (3.1) every half-cycle. This curve will henceforth be called a
'clothoid curve'. The clothoid curve is natural in that the muscles perform contracting and relaxing motions at a uniform speed, and it also resembles quite
closely the observed body shape, as described in Section 3.4. However, in this
hypothesis the rate of contraction of the muscles (the rate of curvature change)
becomes discontinuous at point P, the junction of two half-cycles of the clothoid
spiral. We cannot avoid saying that this muscular movement remains unnatural.
Accordingly, as an approximate body-shape curve during creeping and gliding
movement, I am newly proposing 'a curve whose curvature changes sinusoidally
along the axis of the curve', to represent the gliding motion of a snake.
A curve defined in this way does not yet seem to have been given a popular
name, as far as I know. Accordingly, I intend to call this curve a 'serpenoid
curve', the typical curve observed in a serpent. The rate of curvature change of
this serpenoid curve comes out as sinusoidal in the manner shown by Fig. 3.2(b),

![3.3](Hirose_3_3.svg)

## 3.3 Formulation of the creeping-gliding curve

In this section, I shall formulate the clothoid curve proposed by Umetani
(eqn (3.8)), and the serpenoid curve which I am newly proposing (eqn (3.17)).

### 3.3.1 Formulation for the clothoid curve

![3.4](Hirose_3_4.svg)

![3.5](Hirose_3_5.svg)

Let us formulate the proposed curve on the basis that the hypothesis that the antagonistic muscle alternately repeat contracting and relaxing movements of uniform speed when the snake is gliding steadily. First, we establish the quarter-cycle of this type of curve in a coordinate system, as in Fig. 3.4. When we make the curve consist of line elements of incremental length $\delta s$ (corresponding to snake vertebrae), as shown in Fig. 3.5, from the fact that the curvature change along the body axis is regular, the banding angle $\theta(s)$ shown in the Fig. 3.5 becomes zero at point $\mathrm{O}$ and a maximum at point $\mathrm{P}$, and at an arbitrary point $\mathrm{Q}$ on the body axis, we have $\theta(s) = A \cdot (s/l)$, where the constant $A$ is given by the fact that the summation of the bending angle $\theta(s)$ over the interval $\mathrm{O}\mathrm{P}$ is equal to the winding angle $\alpha$ of Fig. 3.4, that is,

```math
\alpha = \frac{1}{\delta s} \int_{0}^{l} \theta (s) ~ \mathrm{d}s. \qquad\text{(3.2)}
```

The bending angle $\theta(s)$ is given by

```math
\theta(s) = 2\alpha \left(\frac{\delta s}{l}\right)\left(\frac{s}{l}\right). \qquad\text{(3.3)}
```

Meanwhile, over the interval $\mathrm{O}\mathrm{Q}$, from the equation

```math
\alpha - \alpha_s = \frac{1}{\delta s} \int_0^s
 \theta(s) ~ \mathrm{d}s, \qquad\text{(3.4)}
```

When we substitute eqn (3.3) into eqn (3.4), the winding angle $\alpha_s$ at point $\mathrm{Q}$ expressed as follows:

```math
\alpha_s = \left\{ 1 - \left( \frac{s}{l} \right)^2 \right\} \alpha.  \qquad\text{(3.5)}
```

Since the coordinates $x(s), y(s)-$ the x- and y-coordinates of the arbitrary point $\mathrm{Q}-$ can be considered as integrals of the projected length of the line element of interval $\mathrm{O}\mathrm{Q}$ along the $x$-axis and the $y$-axis, we obtain

```math
\left. 
\begin{aligned}
x(s) &= \int_0^s \cos \alpha_s ~ \mathrm{d}s\\
y(s) &= \int_0^s \sin \alpha_s ~ \mathrm{d}s 
\end{aligned}
\right\}. \qquad\text{(3.6)}
```

When we subsitute eqn (3.5) into eqn (3.6) and expand, we have

```math
\begin{bmatrix}
x(s) \\
y(s)
\end{bmatrix} = 
\begin{bmatrix}
\cos \alpha & -\sin \alpha \\
\sin \alpha & \cos \alpha
\end{bmatrix}
\begin{bmatrix}
1 & 0 \\
0 & -1
\end{bmatrix}
\begin{bmatrix}
\int_0^s \cos \left\{ \left(\frac{u}{l}\right)^2 \alpha \right\} \mathrm{d} u \\
\int_0^s \sin \left\{ \left(\frac{u}{l}\right)^2 \alpha \right\} \mathrm{d} u
\end{bmatrix} \qquad\text{(3.7)}
```

Accordingly, if we transform the variable as $(u / l)^2 \alpha = (\pi/2) t^2$ and express the third tirm of the above equation, using the standard form of Fresnel's integrals of eqn (3.1), we obtain 

```math
\begin{bmatrix}
x(s) \\
y(s)
\end{bmatrix} = 
l \sqrt{\frac{\pi}{2\alpha}}
\begin{bmatrix}
\cos \alpha & -\sin \alpha \\
\sin \alpha & \cos \alpha
\end{bmatrix}
\begin{bmatrix}
1 & 0 \\
0 & -1
\end{bmatrix}
\begin{bmatrix}
C\left(\frac{1}{l}\sqrt{\frac{2\alpha}{\pi}} s\right) \\
C\left(\frac{1}{l}\sqrt{\frac{2\alpha}{\pi}} s\right) 
\end{bmatrix} \qquad\text{(3.8)}
```

Equation (3.8) expresses an operation to transform the portion over curve length $l$ from the origin of the clothoid spiral shown in fig 3.3 to the curve shown in 3.4. First it is turned back relative to the $x$-axis, next the $x, y$ coordinate system is rotated with angle $\alpha$, and finally normalization of the size is effected.

### 3.3.2 Formulation for the serpenoid curve

Let us now work out the formulation for the curve newly defined in Section 3.2, that is, the serpenoid curve whose curvature changes sinusoidally over its length. For the serpenoid curve, the bending angle $\theta(s)$ of Fig. 3.5 changes sinusoidally from zero at point $\mathrm{O}$ to a maximum at point $\mathrm{P}$, so $\theta(s)$ can be expressed as

```math
\theta(s) = A sin \left\{\left(\pi / 2\right) \cdot \left(s / l\right)\right\}
```

Accordingly the constant A follows from the substitution of this $\theta(s)$ into eqn (3.2), and the bending angle $\theta(s)$ of the serpenoid curve is finally expressed as follows:

```math
\theta(s) = \left(\frac{\pi}{2}\right) \alpha \left( \frac{\delta s}{l}\right) \sin \left(\frac{\pi s}{2 l}\right) \qquad\text{(3.9)}
```

If we substitute eqn (3.9) into eqn (3.4), the winding angle a, at the arbitrary point $\mathrm{Q}$ on the body axis of the serpenoid curve is expressed as follows:

```math
\alpha_s = \alpha\cos\left(\frac{\pi s}{2 l}\right) \qquad\text{(3.10)}
```

If we substitute eqn (3.10) into eqn (3.6), we can formulate $x(s)$ and $y(s)$. For simplicity, let us first make some observations about $x(s)$. Substituting eqn (3.10) into eqn (3.6),

```math
x(s) = \int_0^s \cos\left\{\cos\left(\frac{\pi s}{2 l}\right)\right\} \mathrm{d} u \qquad\text{(3.11)}
```

When we transform the integral variable as $v = (\pi/2)\cdot(u/l) + (\pi/2)$, we arrive at

```math
x(s) = \int_0^{\frac{\pi s}{2l} + \frac{\pi}{2}} \cos\left(\alpha \sin v\right) \mathrm{d} v \qquad\text{(3.12)}
```

In eqn (3.12), the following type of expansion is possible:

```math
\begin{align*}
\cos (a \sin v) =& J_o(\alpha) + 2J_2(\alpha) \cos 2v + ...\\
                 & ... + 2J_{2m}(\alpha)\cos 2 mv + ...
\end{align*} \qquad\text{(3.13)}
```

where $J_1(\alpha)$ $(n = 0, 1, 2,...)$ denotes a Bessel function of the first kind and is expressed as

```math
J_n(\alpha) = \left(\frac{\alpha}{2}\right)^n \sum_{m=0}^\infty \frac{(-1)^m}{m!\Gamma(n + m + 1)} \left(\frac{\alpha}{2}\right)^{2m} \qquad\text{(3.14)}
```

Therefore, if we substitute eqn (3.13) into eqn (3.11), we arrive at

```math
x(s) = sJ_0 (\alpha) + \frac{4l}{\pi} \sum_{m=0}^\infty J_{2m} (\alpha)\int_{\frac{\pi}{2}}^{\frac{\pi s}{2l} + \frac{\pi}{2}} \cos 2mv ~ \mathrm{d} v \qquad\text{(3.15)}
```

and from computation of the second term of the right-hand side of eqn (3.15), the Bessel function of $x(s)$ follows. Proceeding in the same way, we substitute eqn (3.10) into $y(s)$ of eqn (3.6), and if we adopt the relation

```math
\begin{align*}
\sin(\alpha \sin v) =& 2J_1 (\alpha) \sin v + ... \\
&... + 2J_{2m+1} (\alpha) ~ \sin (2m-1) v + ...
\end{align*} \qquad\text{(3.16)}
```

With the above transformation of variables, we also can formulate y(s). In other words, $x(s)$ and $y(s)$ are each expressed in the following way, using the curve length s as a parameter:

```math
\left.
\begin{aligned}
x(s) &= sJ_0(\alpha) + \frac{4l}{\pi} \sum _{m=1}^\infty \frac{(-1)^m}{2m} J_{2m}(\alpha) \sin \left(m \pi \frac{s}{l}\right)\\
y(s) &= \frac{4l}{\pi} \sum _{m=1}^\infty (-1)^{m-1} \frac{J_{2m-1}(\alpha)}{2m-1} \sin\left(\frac{2m-1}{2}\pi\frac{s}{l}\right)
\end{aligned}
\right\}\qquad\text{(3.17)}
```

The above equation is the function describing a serpenoid curve, and differs from eqn (3.8) in the previous section, representing a periodic function which describes the whole of a creeping gliding figure. Using eqn (3.14), we can obtain in terms of numerical value the Bessel function of the first kind $J_n(a)$ which occurs in eqn (3.17).

## 3.4 Testing and comparison with an observed gliding form

Let us test the two types of curve introduced in the previous section, eqns (3.8) and (3.17), and compare them with the form of snake actually observed. As an example of an observed curve, I allowed a specimen of *Elaphe quadrivirgata* to glide across artificial turf with different friction properties, and used a series of consecutive photographs of its gliding form taken from vertically above. From these photographs I first selected those which exhibited gliding in a constant and uniform direction, and then chose those for gliding as rapidly as possible under similar friction conditions. The number of data points selected was 42. The data of the consecutive photographs were enlarged to measure precisely the centreline and coordinate axes of the gliding figure were set as in Fig. 3.6. The data are normalized by the quarter-cycle of the gliding curve as $x(l)=1$.

![3.6](Hirose_3_6.svg)

First, considering a quarter-cycle as a unit, an evaluation is made of the error value, y, using an area ratio as in Fig. 3.7, in order to measure the agreement of the postulated curve with the observed curve, and calculations are made for all the data. The results are shown in Table 3.1. This table demonstrates that the serpenoid curve is the closest to the observed curve, that the clothoid spiral resembles the observed curve next best, and that the previously proposed curves such as the arc and sine curves fall seriously short in their degree of similarity.

![3.7](Hirose_3_7.svg)

|     | Serpenoid curve | Clothoid curve | Arc | Sine Wave |
| :-- | :---:| :---: | :---: | :---: |
| Error, $\Psi$ | 0.102 | 0.126 | 0.246 |  0.478 |
| | | Table 3.1 Comparison of error value| | |

Next I made a comparison of individual winding angles a in order to determine the differences in degree of similarity in cases where the winding angle $\alpha$ differs. These results are shown in Fig. 3.8. This figure compares the three examples $\alpha = 56^\circ$, $\alpha = 64^\circ$, and $\alpha = 75^\circ$. From these graphs, it is clear that only the serpenoid curve comes within the standard deviation of the observed curvefor all three examples, thus closely resembling the actual gliding snake figure.

![3.6](Hirose_3_8.svg)

[Note from Nico: I don't actually have the raw data from the snake experiments so that is missing from this graph]

From the above, it is apparent that the serpenoid curve newly advocated in
Section 3.2 best resembles the actual form of the snake when creeping and
gliding steadily, when one compares this curve with other curves proposed up to the present, and that the clothoid spiral follows it in closeness of similarity.
