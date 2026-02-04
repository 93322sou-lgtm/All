const chart = LightweightCharts.createChart(
    document.getElementById("chart"),
    {
        layout: {
            background: { color: "#ffffff" },
            textColor: "#000"
        },
        timeScale: {
            timeVisible: true,
            secondsVisible: false
        }
    }
);

const candleSeries = chart.addCandlestickSeries();

async function loadCandles() {
    const res = await fetch("/candles");
    const data = await res.json();

    const candles = data.result.map(c => ({
        time: c.time,
        open: c.open,
        high: c.high,
        low: c.low,
        close: c.close
    }));

    candleSeries.setData(candles);
}

// load initially
loadCandles();

// refresh every 5 minutes
setInterval(loadCandles, 300000);
