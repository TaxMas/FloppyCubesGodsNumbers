# God's Numbers for 1×2×2, 1×3×3, 1×4×4, and 1×5×5 Rubik's Cubes

This repository contains Python programs used to compute the God Numbers of the 1×3×3, 1×4×4, and 1×5×5 Rubik's Cubes under different move metrics.

The 1×2×2 case has also been included. However, since its solution is trivial, its God Number was calculated by hand rather than using a computer program.

The program starts from the solved state of the puzzle and performs a breadth-first search (BFS) through the state space.

First, it generates every position that can be reached in one move from the solved state. Then, it generates all previously unseen positions that can be reached in two moves, followed by those at three moves, and so on.

At each depth, only new positions that have not been discovered before are added. This guarantees that every position is assigned its shortest possible distance from the solved state.

Eventually, the algorithm reaches a depth at which no new positions can be generated. At that point, every reachable state has already been explored, so the search stops. The last depth that produced new positions is the God Number for the chosen puzzle and move metric.

# Progress indicator

Since the 1×5×5 cube has a much larger state space than the other puzzles, its computation can take a considerable amount of time.

To make the execution easier to monitor, the program includes a simple progress indicator that reports the estimated completion percentage in 10% increments.

Please note that this percentage only reflects the progress of the main search. Once it reaches 100%, the program still requires some additional time to verify that no new states can be generated. Therefore, the computation is not necessarily finished as soon as the progress indicator reaches 100%.

# Notation
Click [here](https://www.speedsolving.com/wiki/index.php?title=Metric) to see the meaning of each metric.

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
    <td rowspan="2">1×4×4</td>
    <td rowspan="2">20,736</td>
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
    <td rowspan="2">1×5×5</td>
    <td rowspan="2">2,654,208</td>
    <td>OBTM</td>
    <td><b>14</b></td>
    <td><code>F B R Fw Bw Rw F B R Fw Rw Bw Rw Bw</code></td>
  </tr>
  <tr>
    <td>BTM</td>
    <td><b>10</b></td>
    <td><code>F L B L m Bw rm bs Rw s</code></td>
  </tr>
</table>

<table>
  <tr>
    <th>Moves</th>
    <th>1×2×2 HTM</th>
    <th>1×3×3 HTM</th>
    <th>1×3×3 STM</th>
    <th>1×4×4 OBTM</th>
    <th>1×4×4 BTM</th>
    <th>1×5×5 OBTM</th>
    <th>1×5×5 BTM</th>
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
  </tr>

  <tr>
    <td>1</td>
    <td align="right">2</td>
    <td align="right">4</td>
    <td align="right">6</td>
    <td align="right">6</td>
    <td align="right">12</td>
    <td align="right">8</td>
    <td align="right">20</td>
  </tr>

  <tr>
    <td>2</td>
    <td align="right">2</td>
    <td align="right">10</td>
    <td align="right">17</td>
    <td align="right">24</td>
    <td align="right">73</td>
    <td align="right">44</td>
    <td align="right">206</td>
  </tr>

  <tr>
    <td>3</td>
    <td align="right">1</td>
    <td align="right">24</td>
    <td align="right">40</td>
    <td align="right">91</td>
    <td align="right">388</td>
    <td align="right">232</td>
    <td align="right">1828</td>
  </tr>

  <tr>
    <td>4</td>
    <td></td>
    <td align="right">53</td>
    <td align="right">72</td>
    <td align="right">339</td>
    <td align="right">1823</td>
    <td align="right">1206</td>
    <td align="right">15356</td>
  </tr>

  <tr>
    <td>5</td>
    <td></td>
    <td align="right">64</td>
    <td align="right">39</td>
    <td align="right">1086</td>
    <td align="right">5257</td>
    <td align="right">5704</td>
    <td align="right">96018</td>
  </tr>

  <tr>
    <td>6</td>
    <td></td>
    <td align="right">31</td>
    <td align="right">17</td>
    <td align="right">2670</td>
    <td align="right">9269</td>
    <td align="right">23820</td>
    <td align="right">454889</td>
  </tr>

  <tr>
    <td>7</td>
    <td></td>
    <td align="right">4</td>
    <td></td>
    <td align="right">4754</td>
    <td align="right">3641</td>
    <td align="right">86972</td>
    <td align="right">1076848</td>
  </tr>

  <tr>
    <td>8</td>
    <td></td>
    <td align="right">1</td>
    <td></td>
    <td align="right">5562</td>
    <td align="right">272</td>
    <td align="right">264308</td>
    <td align="right">905210</td>
  </tr>

  <tr>
    <td>9</td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">4139</td>
    <td></td>
    <td align="right">593184</td>
    <td align="right">103548</td>
  </tr>

  <tr>
    <td>10</td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">1772</td>
    <td></td>
    <td align="right">834637</td>
    <td align="right">284</td>
  </tr>

  <tr>
    <td>11</td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">292</td>
    <td></td>
    <td align="right">617356</td>
    <td></td>
  </tr>

  <tr>
    <td>12</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">202056</td>
    <td></td>
  </tr>

  <tr>
    <td>13</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">23648</td>
    <td></td>
  </tr>

  <tr>
    <td>14</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td align="right">1032</td>
    <td></td>
  </tr>

  <tr>
    <td>Total</td>
    <td align="center">6</td>
    <td align="center" colspan="2">192</td>
    <td align="center" colspan="2">20,736</td>
    <td align="center" colspan="2">2,654,208</td>
  </tr>

  <tr>
    <td>Average</td>
    <td align="right">1.5</td>
    <td align="right">4.427</td>
    <td align="right">3.880</td>
    <td align="right">7.672</td>
    <td align="right">5.699</td>
    <td align="right">9.842</td>
    <td align="right">7.155</td>
  </tr>
</table>
