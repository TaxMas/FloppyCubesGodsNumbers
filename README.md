# God's Numbers for 1×2×2, 1×3×3, 1×4×4, and 1×5×5 Rubik's Cubes

This repository contains Python programs used to compute the God Numbers of the 1×3×3, 1×4×4, and 1×5×5 Rubik's Cubes under different move metrics.

The 1×2×2 case has also been included. However, since its solution is trivial, its God Number was calculated by hand rather than using a computer program.

The program starts from the solved state of the puzzle and performs a breadth-first search (BFS) through the state space.

First, it generates every position that can be reached in one move from the solved state. Then, it generates all previously unseen positions that can be reached in two moves, followed by those at three moves, and so on.

At each depth, only new positions that have not been discovered before are added. This guarantees that every position is assigned its shortest possible distance from the solved state.

Eventually, the algorithm reaches a depth at which no new positions can be generated. At that point, every reachable state has already been explored, so the search stops. The last depth that produced new positions is the God Number for the chosen puzzle and move metric.

# Cube state count

The total number of possible configurations of a $1 \times n \times n$ cube is given by:

$$
N(n) = 4! \cdot 2^{3e} \cdot (4!)^{2k} \cdot 2^{2ke} \cdot 6^{k^2} \cdot \left(\frac{1}{4}\right)^{1-e}
$$

where:

- $n$ is the puzzle size.
- $`e = \begin{cases} 1 & \text{if } n \text{ is odd} \\ 0 & \text{if } n \text{ is even} \end{cases}`$
- $`k = \left\lfloor \frac{n-2}{2} \right\rfloor`$

Each factor accounts for a different group of pieces:

- **Corners:** $4!$, accounting for the permutations of the four corner pieces.
- **Middle Edges:** $2^{3e}$, accounting for their orientations. Since the orientation of the last edge is determined by the other three, only three independent binary choices exist. They only exist on odd-sized cubes.
- **Wings:** $(4!)^{2k}$. Each set of wings has $4!$ possible permutations, and there are $k$ sets per axis. The factor of $2$ accounts for the edges of both axes.
- **Plus Centers:** $2^{2ke}$. Each set of plus centers has $2$ possible arrangements, and there are $k$ sets per axis. The factor of $2$ accounts for both axes. They only exist on odd-sized cubes.
- **X-Centers:** $6^{k^2}$. Each set of x-centers has $6$ possible arrangements, and there are $k^2$ sets per axis.
- **Fixed centers correction:** $\left(\frac{1}{4}\right)^{1-e}$. Even-sized cubes have no fixed centers, so rotating the whole cube does not change its state. This removes the $4$ equivalent orientations that would otherwise be counted as different configurations.

<table>
  <tr>
    <th>Cube</th>
    <td align="center">1×2×2</td>
    <td align="center">1×3×3</td>
    <td align="center">1×4×4</td>
    <td align="center">1×5×5</td>
    <td align="center">1×6×6</td>
    <td align="center">1×7×7</td>
  </tr>

  <tr>
    <th>Combinations</th>
    <td align="right">6</td>
    <td align="right">192</td>
    <td align="right">20,736</td>
    <td align="right">2,654,208</td>
    <td align="right">2,579,890,176</td>
    <td align="right">1,320,903,770,112</td>
  </tr>  
</table>

## Python implementation

You can use this Python code to compute the number of configurations for any $n \geq 2$:

```python
def N(n):
    e = n % 2
    k = (n - 2) // 2
    return 24 * 8**e * 576**k * 4**(k * e) * 6**(k**2) // 4**(1 - e)
```

# Progress indicator

Since the 1×5×5 cube has a much larger state space than the other puzzles, its computation can take a considerable amount of time.

To make the execution easier to monitor, the program includes a simple progress indicator that reports the estimated completion percentage in 10% increments.

Please note that this percentage only reflects the progress of the main search. Once it reaches 100%, the program still requires some additional time to verify that no new states can be generated. Therefore, the computation is not necessarily finished as soon as the progress indicator reaches 100%.

# Notation

## 1×2×2 Cube

- **F**: Turn the front layer 180°.
- **R**: Turn the right layer 180°.

## 1×3×3 Cube

- **F**: Turn the front layer 180°.
- **R**: Turn the right layer 180°.
- **B**: Turn the back layer 180°.
- **L**: Turn the left layer 180°.
- **M**: Turn the vertical middle layer 180°.
- **S**: Turn the horizontal middle layer 180°.

## 1×4×4 Cube

- **F**: Turn the front layer 180°.
- **Fw**: Turn the front two layers 180°.
- **f**: Turn the inner front layer 180°.
- **R**: Turn the right layer 180°.
- **Rw**: Turn the right two layers 180°.
- **r**: Turn the inner right layer 180°.
- **B**: Turn the back layer 180°.
- **b**: Turn the inner back layer 180°.
- **L**: Turn the left layer 180°.
- **l**: Turn the inner left layer 180°.
- **M**: Turn the two vertical middle layers 180°.
- **S**: Turn the two horizontal middle layers 180°.

## 1×5×5 Cube

- **F**: Turn the front layer 180°.
- **Fw**: Turn the front two layers 180°.
- **f**: Turn the inner front layer 180°.
- **R**: Turn the right layer 180°.
- **Rw**: Turn the right two layers 180°.
- **r**: Turn the inner right layer 180°.
- **B**: Turn the back layer 180°.
- **Bw**: Turn the back two layers 180°.
- **b**: Turn the inner back layer 180°.
- **L**: Turn the left layer 180°.
- **Lw**: Turn the left two layers 180°.
- **l**: Turn the inner left layer 180°.
- **M**: Turn the three vertical middle layers 180°.
- **m**: Turn the central vertical middle layer 180°.
- **S**: Turn the three horizontal middle layers 180°.
- **s**: Turn the central horizontal middle layer 180°.
- **rm**: Turn the central vertical middle layer and the inner right layer 180°.
- **lm**: Turn the central vertical middle layer and the inner left layer 180°.
- **fs**: Turn the central horizontal middle layer and the inner front layer 180°.
- **bs**: Turn the central horizontal middle layer and the inner back layer 180°.

# Metrics

Each 180° turn counts as a single move, and whole-puzzle rotations are free.

- **HTM** (Half Turn Metric): any turn of an outer face counts as 1 move.
- **SSTM** (Single Slice Turn Metric): any turn of any single layer, outer or inner, counts as 1 move.
- **OBTM** (Outer Block Turn Metric): any turn of a block of contiguous layers that includes an outer face counts as 1 move.
- **BTM** (Block Turn Metric): any turn of a block of contiguous layers, outer or inner, counts as 1 move.
- **ATM** (Axial Turn Metric): any combination of turns around the same axis counts as 1 move.

On the 1x3x3 only, SSTM is referred to as **STM** (Slice Turn Metric), and it is equivalent to ATM.

Click [here](https://www.speedsolving.com/wiki/index.php?title=Metric) for more info about metrics.

# Results
<table>
  <tr>
    <th>Puzzle</th>
    <th>Scrambles</th>
    <th>Metric</th>
    <th>God's Number</th>
    <th>Examples</th>
  </tr>

  <tr>
    <td>1×2×2</td>
    <td>6</td>
    <td>HTM</td>
    <td><b>3</b></td>
    <td><code>F R F</code></td>
  </tr>

  <tr>
    <td rowspan="2">1×3×3</td>
    <td rowspan="2">192</td>
    <td>HTM</td>
    <td><b>8</b></td>
    <td><code>R F L R F R B F</code></td>
  </tr>
  <tr>
    <td>STM</td>
    <td><b>6</b></td>
    <td><code>F R S L F M</code>, <code>F R F R F R</code></td>
  </tr>
  
  <tr>
    <td rowspan="4">1×4×4</td>
    <td rowspan="4">20,736</td>
    <td>OBTM</td>
    <td><b>11</b></td>
    <td><code>F B Fw R Fw Rw B L Rw B Fw</code></td>
  </tr>
  <tr>
    <td>BTM</td>
    <td><b>8</b></td>
    <td><code>F R S Rw b l Fw M</code></td>
  </tr>
  <tr>
    <td>SSTM</td>
    <td><b>10</b></td>
    <td><code>F R F R r b l F f R</code></td>
  </tr>
  <tr>
    <td>ATM</td>
    <td><b>8</b></td>
    <td><code>F R f r F R+l F+b R</code></td>
  </tr>

  <tr>
    <td rowspan="4">1×5×5</td>
    <td rowspan="4">2,654,208</td>
    <td>OBTM</td>
    <td><b>14</b></td>
    <td><code>F B R Fw Bw Rw F B R Fw Rw Bw Rw Bw</code></td>
  </tr>
  <tr>
    <td>BTM</td>
    <td><b>10</b></td>
    <td><code>F L B L m Bw rm bs Rw s</code></td>
  </tr>
  <tr>
    <td>SSTM</td>
    <td><b>12</b></td>
    <td><code>F B R F L r f L s l B R</code></td>
  </tr>
  <tr>
    <td>ATM</td>
    <td><b>8</b></td>
    <td><code>R F R F Rw Fw Rw Fw</code></td>
  </tr>
</table>

> **Note (ATM only):** `+` joins layer turns on the same axis, which count as a single move. For example, `R+l` turns the `R` and `l` layers together.

<table>
  <tr>
    <th>Moves</th>
    <th>1×2×2 HTM</th>
    <th>1×3×3 HTM</th>
    <th>1×3×3 STM</th>
    <th>1×4×4 OBTM</th>
    <th>1×4×4 BTM</th>
    <th>1×4×4 SSTM</th>
    <th>1×4×4 ATM</th>
    <th>1×5×5 OBTM</th>
    <th>1×5×5 BTM</th>
    <th>1×5×5 SSTM</th>
    <th>1×5×5 ATM</th>
  </tr>

  <tr>
    <td>0</td>
    <td align="right">1</td>
    <td align="right">1</td>
    <td align="right">1</td>
    <td align="right">1</td>
    <td align="right">1</td>
    <td align="right">1</td>
    <td align="right">1</td>
    <td align="right">1</td>
    <td align="right">1</td>
    <td align="right">1</td>
    <td align="right">1</td>
  </tr>

  <tr>
    <td>1</td>
    <td align="right">2</td>
    <td align="right">4</td>
    <td align="right">6</td>
    <td align="right">6</td>
    <td align="right">12</td>
    <td align="right">8</td>
    <td align="right">14</td>
    <td align="right">8</td>
    <td align="right">20</td>
    <td align="right">10</td>
    <td align="right">30</td>
  </tr>

  <tr>
    <td>2</td>
    <td align="right">2</td>
    <td align="right">10</td>
    <td align="right">17</td>
    <td align="right">24</td>
    <td align="right">73</td>
    <td align="right">38</td>
    <td align="right">97</td>
    <td align="right">44</td>
    <td align="right">206</td>
    <td align="right">69</td>
    <td align="right">441</td>
  </tr>

  <tr>
    <td>3</td>
    <td align="right">1</td>
    <td align="right">24</td>
    <td align="right">40</td>
    <td align="right">91</td>
    <td align="right">388</td>
    <td align="right">160</td>
    <td align="right">555</td>
    <td align="right">232</td>
    <td align="right">1828</td>
    <td align="right">412</td>
    <td align="right">5103</td>
  </tr>

  <tr>
    <td>4</td>
    <td></td>
    <td align="right">53</td>
    <td align="right">72</td>
    <td align="right">339</td>
    <td align="right">1823</td>
    <td align="right">616</td>
    <td align="right">2825</td>
    <td align="right">1206</td>
    <td align="right">15356</td>
    <td align="right">2219</td>
    <td align="right">57185</td>
  </tr>

  <tr>
    <td>5</td>
    <td></td>
    <td align="right">64</td>
    <td align="right">39</td>
    <td align="right">1086</td>
    <td align="right">5257</td>
    <td align="right">1788</td>
    <td align="right">7342</td>
    <td align="right">5704</td>
    <td align="right">96018</td>
    <td align="right">10688</td>
    <td align="right">357741</td>
  </tr>

  <tr>
    <td>6</td>
    <td></td>
    <td align="right">31</td>
    <td align="right">17</td>
    <td align="right">2670</td>
    <td align="right">9269</td>
    <td align="right">4062</td>
    <td align="right">9158</td>
    <td align="right">23820</td>
    <td align="right">454889</td>
    <td align="right">45250</td>
    <td align="right">1204907</td>
  </tr>

  <tr>
    <td>7</td>
    <td></td>
    <td align="right">4</td>
    <td></td>
    <td align="right">4754</td>
    <td align="right">3641</td>
    <td align="right">6180</td>
    <td align="right">708</td>
    <td align="right">86972</td>
    <td align="right">1076848</td>
    <td align="right">160443</td>
    <td align="right">874129</td>
  </tr>

  <tr>
    <td>8</td>
    <td></td>
    <td align="right">1</td>
    <td></td>
    <td align="right">5562</td>
    <td align="right">272</td>
    <td align="right">5175</td>
    <td align="right">36</td>
    <td align="right">264308</td>
    <td align="right">905210</td>
    <td align="right">434730</td>
    <td align="right">154671</td>
  </tr>

  <tr>
    <td>9</td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">4139</td>
    <td></td>
    <td align="right">2232</td>
    <td></td>
    <td align="right">593184</td>
    <td align="right">103548</td>
    <td align="right">776274</td>
    <td></td>
  </tr>

  <tr>
    <td>10</td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">1772</td>
    <td></td>
    <td align="right">476</td>
    <td></td>
    <td align="right">834637</td>
    <td align="right">284</td>
    <td align="right">802983</td>
    <td></td>
  </tr>

  <tr>
    <td>11</td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">292</td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">617356</td>
    <td></td>
    <td align="right">361636</td>
    <td></td>
  </tr>

  <tr>
    <td>12</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">202056</td>
    <td></td>
    <td align="right">59493</td>
    <td></td>
  </tr>

  <tr>
    <td>13</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">23648</td>
    <td></td>
    <td></td>
    <td></td>
  </tr>

  <tr>
    <td>14</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">1032</td>
    <td></td>
    <td></td>
    <td></td>
  </tr>

  <tr>
    <td>Total</td>
    <td align="center">6</td>
    <td align="center" colspan="2">192</td>
    <td align="center" colspan="4">20,736</td>
    <td align="center" colspan="4">2,654,208</td>
  </tr>

  <tr>
    <td>Average</td>
    <td align="right">1.5</td>
    <td align="right">4.427</td>
    <td align="right">3.880</td>
    <td align="right">7.672</td>
    <td align="right">5.699</td>
    <td align="right">7.034</td>
    <td align="right">5.308</td>
    <td align="right">9.842</td>
    <td align="right">7.155</td>
    <td align="right">9.285</td>
    <td align="right">6.262</td>
  </tr>
</table>
