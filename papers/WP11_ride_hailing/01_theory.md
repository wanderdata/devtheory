# A ride-hailing platform in a small open dual economy: model and derivations

Technical appendix to [A Ride-Hailing Platform in a Dual Economy: Model and Evidence from Mexican Cities](WP11_ride_hailing_platform.md). The code is [`platform_model.py`](../../empirics/code/ride_hailing/platform_model.py), which uses the same symbols; the identities and Proposition 1 are checked numerically in its tests.

## 1. Environment

The tradable good is the numeraire. The working-age population has mass one. Each person chooses one activity $j$: non-employment ($H$), formal wage work ($F$), informal services ($I$), licensed taxi driving ($T$) or driving for the platform ($P$). Incomes are pooled, as in a representative household, so the model describes aggregate and group incomes and not the distribution across individuals.

### Production

Formal firms produce tradables and services with labour and a fixed factor,

$$Y_X = A_X L_X^{\alpha}, \qquad Y_N = A_N L_N^{\alpha}, \qquad W = \alpha A_X L_X^{\alpha-1} = \alpha P A_N L_N^{\alpha-1},$$

where $W$ is the labour cost per worker and $P$ the price of services. Informal services are produced one for one with labour at productivity $a_I$, so an informal worker earns $y_I = P a_I$. Formal and informal services are perfect substitutes in consumption.

Labour taxes and contributions are a share $\tau$ of formal labour cost, of which workers value a share $\beta$ as benefits. The perceived formal wage is $v_F = (1-\tau_e)W$ with $\tau_e = \tau(1-\beta)$, and $\tau_e W$ is the fiscal surplus per formal worker.

### Taxis

A taxi driver supplies $e_T$ rides at price $p_T$, pays $c_T$ units of the tradable good for the vehicle, fuel and insurance, and pays a licence rent $R \ge 0$. Licences are fixed at $\bar L_T$. Earnings are $y_T = p_T e_T - c_T - R$, with

$$L_T \le \bar L_T, \qquad R \ge 0, \qquad R\,(\bar L_T - L_T) = 0.$$

### The platform

A platform driver supplies $e_P$ rides. The platform keeps a commission $\phi$ of the fare and withholds taxes $t_P$; the driver pays $c_P$ for the vehicle and, under some policies, a contribution $s$ of net earnings. Perceived earnings are

$$y_P = \big[1 - s(1-\beta)\big]\big[(1-\phi-t_P)\,p_P e_P - c_P\big].$$

Entry is free, so $L_P$ is set by labour supply. Of each unit of commission, $\kappa$ is the resource cost of intermediation (software, support, insurance, marketing), of which $\nu$ is bought from domestic services and $\kappa - \nu$ is imported; $1-\kappa$ is profit. A foreign owner takes the profit abroad. Let $\Phi = \phi\, p_P e_P L_P$ denote total commissions.

### Preferences

Consumption is a CES aggregate, with elasticity $\varepsilon$, of other goods and point-to-point rides. Other goods are a Cobb–Douglas aggregate of tradables (share $\psi$) and services. Rides are a CES aggregate of taxi and platform rides with elasticity $\sigma > 1$ and weights $1$ and $\omega$,

$$p_M = \left(p_T^{1-\sigma} + \omega\, p_P^{1-\sigma}\right)^{1/(1-\sigma)}.$$

The weight $\omega$ summarises everything that makes a platform ride more or less attractive than a taxi at the same fare: waiting time, certainty about the price, safety and payment options. Before entry $\omega = 0$.

Activity choice follows a three-level nested logit in units of real consumption: work or not; formal or self-directed work; and services, taxi or platform within self-directed work. With scale parameters $k_1 \le k_2 \le k_3$, constants $a_j$ and price index $P_C$, the surplus of the working-age population is

$$S = \frac{1}{k_1}\ln\!\left(1 + e^{k_1 V_W}\right),\quad V_W = \frac{1}{k_2}\ln\!\left(e^{k_2 (v_F/P_C + a_F)} + e^{k_2 V_S}\right),\quad V_S = \frac{1}{k_3}\ln\!\sum_{j\in\{I,T,P\}} e^{k_3(y_j/P_C + a_j)}.$$

By the Williams–Daly–Zachary theorem $\partial S/\partial(y_j/P_C) = L_j$. Because utility is linear in real consumption, $S$ is measured in consumption units and welfare is $\mathcal W = S + \Lambda/P_C$, where $\Lambda$ collects incomes that do not depend on activity: profits of formal firms, licence rents, taxes returned as transfers, and the platform's profit when the owner is domestic.

### Equilibrium

Given $\omega$ and policies, an equilibrium is a vector $(W, P, p_T, p_P, y_T)$ and either $R$ or $L_T$ such that formal labour demand equals $L_F$, the markets for services, taxi rides and platform rides clear, and the licence condition holds. The services market includes the platform's domestic purchases $\nu\Phi$. The tradable market then clears by Walras' law:

$$Y_X - C_X - c_T L_T - c_P L_P = (\kappa - \nu)\Phi + (1-\kappa)\Phi\cdot\mathbb 1[\text{foreign owner}]. \tag{1}$$

The left side is the trade surplus in goods once vehicle costs are met. The right side is what the platform takes out of the country.

## 2. Propositions

### Proposition 1 (welfare)

Let $f$ be the cost of intermediation per ride net of domestic profit (resource costs, whether bought at home or abroad, and foreign profit), $f = \Phi(1 - \pi_d)/Q_P$, with $Q_P = e_P L_P$ and $\pi_d$ equal to $1-\kappa$ for a domestic owner and zero for a foreign one, and let $\theta_P$ be taxes plus domestic profit per platform ride. For a small change in $\omega$ or in policy,

$$P_C\, d\mathcal W = \underbrace{C_M\text{-value of } d\omega}_{\text{ride quality}} + \tau_e W\, dL_F + R\, dL_T + \theta_P\, dQ_P - Q_P\, df + \nu\,\Phi\,\frac{dP}{P},$$

where the last term uses the share $\nu$ of commissions spent on domestic services and is negligible in the calibration.

Proof. Differentiate $\mathcal W = S + \Lambda/P_C$. With $I$ total income, Shephard's lemma gives $I\, dP_C/P_C = \sum_g C_g\, dp_g - B\,d\omega$, where $B\,d\omega$ is the value of the quality change at given prices. Using $\partial S/\partial (y_j/P_C) = L_j$,

$$P_C\,d\mathcal W = \sum_j L_j\, dy_j + d\Lambda - \sum_g C_g\, dp_g + B\, d\omega .$$

Price changes of services and taxi rides are transfers between buyers and sellers and cancel: formal profits change by $Y_N\,dP - (L_X+L_N)\,dW$ by Hotelling's lemma, informal earnings by $a_I\,dP$ per worker, and $L_T\,dy_T + d(RL_T) = Q_T\,dp_T + R\,dL_T$. The change in formal take-home pay and payroll revenue is $L_F\,dW + \tau_e W\,dL_F$. For the platform, $L_P\,dy_P$ plus the change in taxes and domestic profit equals $Q_P\,dp_P - Q_P\,df + \theta_P\,dQ_P$, because the fare covers earnings, vehicle costs, $f$ and $\theta_P$. Services sold to the platform are the one sale without a domestic buyer, which gives the last term. Adding up leaves the expression above. $\blacksquare$

The proposition orders the channels. Apart from the quality of the service, aggregate welfare moves only through quantities that were distorted to begin with (formal employment, taxis under binding licences, taxed rides) and through the cost of intermediation per ride. Gross job creation does not appear: a driver is worth to the economy the ride value net of the vehicle, the intermediation and the next best use of the driver's time.

### Proposition 2 (incumbents)

While licences bind, $dL_T = 0$ and the fall in taxi fares is a transfer from licence holders to riders and drivers. Once $R = 0$, further entry displaces taxi drivers, with no first-order efficiency loss because the wedge $R$ has vanished. In both regimes $R\,dL_T = 0$.

It follows that incumbents' losses are a distributional cost and not a deduction from aggregate welfare, whatever their size. The argument assumes that licence rents reflect scarcity and not the recovery of a useful investment.

### Proposition 3 (fiscal effect and diversion)

Let $\delta_F = -dL_F/dL_P$ be the number of formal jobs lost per platform job. Holding prices constant, entry raises the fiscal balance if and only if

$$\delta_F < \delta_F^{*} = \frac{t_P\, p_P e_P + s(1-\beta)\,\tilde y_P}{\tau_e W},$$

with $\tilde y_P$ earnings net of vehicle costs. When platform rides are untaxed, as in Mexico before the 2020 withholding scheme, $\delta_F^* = 0$: any diversion from formal work has a fiscal cost. In general equilibrium payroll revenue also moves with $W$, which the proposition holds constant; in the calibrated model this effect dominates.

### Proposition 4 (ownership)

For a given commission, replacing a foreign owner by a domestic one with the same costs raises national income, to first order, by the platform's profit $(1-\kappa)\Phi$ and not by the commission $\Phi$. The resource cost $\kappa\Phi$ is paid under either owner.

Proof. The owner changes $\pi_d$ from $0$ to $1-\kappa$ in (1) and in $\Lambda$; the general-equilibrium responses to this transfer enter welfare only through the wedges of Proposition 1. $\blacksquare$

### Proposition 5 (external balance and structural transformation)

By (1), payments abroad and vehicle costs must be met with tradables. If spending on tradables does not fall by as much, $Y_X$ and $L_X$ must rise, which by the first-order condition requires a lower $W$ in units of tradables; a lower $P$ releases labour from services and brings it about. A service that is consumed at home and intermediated from abroad is therefore financed by more tradable output or less tradable consumption. This is the reverse of the effect of a resource windfall in Wander (2026c), and it is a cost of the service and not a gain in itself.

### Proposition 6 (commission)

Let a platform with constant marginal intermediation cost $\mu$ per ride face residual demand elasticity $\epsilon_r$ and driver supply elasticity $\eta_P$ with respect to gross receipts per ride $w = (1-\phi)p_P$. Profit maximisation gives

$$\frac{p_P - w - \mu}{p_P} = \frac{1}{\epsilon_r} + \frac{w}{p_P}\,\frac{1}{\eta_P}.$$

With $\mu = \kappa\phi p_P$ the left side is $(1-\kappa)\phi$. An observed commission thus implies a residual elasticity. The markup has two sources: market power over riders and market power over drivers, and the second falls on the driver. The main model takes $\phi$ as given and does not impose this condition, which its calibration violates: the assumed margin of 5% of the fare would require $\epsilon_r \ge 20$, against about 2 in the model's equilibrium. Section 6.3 of the paper discusses what follows for ownership.

## 3. Growth

The static model has no growth. To connect it to the learning equation of Wander (2026c), productivity of formal firms is allowed to depend on employment where learning takes place,

$$\frac{\Delta A}{A} = \lambda\left(\Delta L_X + s_N\,\Delta L_N\right),$$

with $\lambda$ and $s_N$ from that equation evaluated at its calibrated productivity. Platform driving is assigned no learning. This is an assumption and not a finding; the result of interest is how much learning-relevant employment the shock moves, which does not depend on $\lambda$.

## 4. Gross domestic product and national income

Two bookkeeping conventions give different GDP for the same economy. If riders and drivers buy intermediation from a non-resident, the commission is a services import and the platform adds no domestic value of its own. If a resident affiliate books the commission, its profit $(1-\kappa)\Phi$ is domestic value added and then leaves as primary income. Gross national income is the same in both cases, and is the measure used here.

## 5. Comparison shocks

Two alternatives with the same number of jobs are used as benchmarks. The first is the same platform with a domestic owner. The second is a formal plant owned abroad that sells tradables, hires $L_Z$ workers at the market cost $W$, has the same labour share $\alpha$ as other formal firms, pays tax $t_\pi$ on profits and takes the rest abroad. Its workers count fully in the learning equation.

## Reference

Wander, P. (2026c). [A segment trap: a minimal model of why middle-income economies get stuck](../WP04_trap_model/WP04_segment_trap_model.md). Working paper, UN-ECLAC.
