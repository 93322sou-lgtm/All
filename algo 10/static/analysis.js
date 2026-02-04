async function loadAnalysis() {

    const res = await fetch("analysis.json");
    const d = await res.json();

    const html = `
<div class="line">Volatility: ${d.volatility.trend} | ${d.volatility.value} | ${d.volatility.percent} %</div>
<div class="line">Downward Move</div>
<div class="line">in Strong Bearish Trend</div>
<div class="line">Narrow CPR of ${d.cpr.low} - ${d.cpr.high}</div>
<div class="sep">------------------------------</div>

<div class="line">0</div>
<div class="line">B : ${d.b.low} ~ ${d.b.high}</div>
<div class="line">${d.b.ratio}</div>
<div class="sep">------------------------------</div>

<div class="line">${d.range.low} ~ (${d.range.mid} : ${d.range.high})</div>

<div class="line">EMA5 : ${d.ema5.trend} | ${d.ema5.value} | ${d.ema5.diff}</div>
<div class="line">EMA9 : ${d.ema9.trend} | ${d.ema9.value} | ${d.ema9.diff}</div>
<div class="line">EMA14: ${d.ema14.trend} | ${d.ema14.value} | ${d.ema14.diff}</div>
<div class="line">EMA20: ${d.ema20.trend} | ${d.ema20.value} | ${d.ema20.diff}</div>

<div class="sep">------------------------------</div>

<div class="line">RSI : ${d.rsi.trend} | ${d.rsi.value} | ${d.rsi.prev} | ${d.rsi.diff}</div>
<div class="line">ADX : ${d.adx.trend} | ${d.adx.value} | ${d.adx.prev} | ${d.adx.diff}</div>
<div class="line">+DI : ${d.plus_di.trend} | ${d.plus_di.value} | ${d.plus_di.diff}</div>
<div class="line">-DI : ${d.minus_di.trend} | ${d.minus_di.value} | ${d.minus_di.diff}</div>

<div class="sep">------------------------------</div>

<div class="line">Vol : ${d.volume.trend} | ${d.volume.value} | ${d.volume.diff}</div>
<div class="line">VMA : ${d.vma.trend} | ${d.vma.value}</div>
<div class="line">vmagaps : ${d.vmagaps.trend} | ${d.vmagaps.value} | ${d.vmagaps.diff}</div>

<div class="sep">------------------------------</div>

<div class="line">SL : ${d.sl.text}</div>
<div class="line">Last Candle Size ${d.last_candle_size}</div>
<div class="line">${d.pnl} for tax ${d.tax}</div>
`;

    document.getElementById("panel").innerHTML = html;
}

loadAnalysis();

/* auto refresh every 5 sec */
setInterval(loadAnalysis, 5000);