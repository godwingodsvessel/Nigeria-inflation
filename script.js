let allData = [];
let chartInstances = {};

document.addEventListener("DOMContentLoaded", () => {
  try {
    // Attempt to use the global inflationData object from data.js
    if (typeof inflationData !== 'undefined') {
        const data = inflationData;
        allData = data.full_data; 
        
        populateFilters(data);
        updateDashboard(); 
    } else {
        console.error("Inflation data not found. Ensure data.js is loaded.");
        // Fallback or error message for user
        document.querySelector('.dashboard-container').innerHTML = '<h2 style="color:red; text-align:center; padding: 2rem;">Error: Data could not be loaded. Please ensure data.js is in the same directory.</h2>';
    }

  } catch (error) {
    console.error("Error initializing dashboard:", error);
  }
});

function populateFilters(data) {
  const decades = Object.keys(data.decade_averages);
  const decadeSelect = document.getElementById("decade-filter");
  
  // Clear existing options just in case
  decadeSelect.innerHTML = '<option value="all">All Decades</option>';

  decades.forEach(decade => {
    const option = document.createElement("option");
    option.value = decade;
    option.textContent = `${decade}s`;
    decadeSelect.appendChild(option);
  });

  const years = data.full_data.map(d => d.year);
  const startSelect = document.getElementById("start-year");
  const endSelect = document.getElementById("end-year");
  
  startSelect.innerHTML = '';
  endSelect.innerHTML = '';

  years.forEach(year => {
    startSelect.add(new Option(year, year));
    endSelect.add(new Option(year, year));
  });

  // Set defaults
  startSelect.value = years[0];
  endSelect.value = years[years.length - 1];

  setupEventListeners();
}

function setupEventListeners() {
  const decadeFilter = document.getElementById("decade-filter");
  const startYear = document.getElementById("start-year");
  const endYear = document.getElementById("end-year");
  const resetBtn = document.getElementById("reset-filters");

  decadeFilter.addEventListener("change", (e) => {
    const val = e.target.value;
    if (val === "all") {
        startYear.value = allData[0].year;
        endYear.value = allData[allData.length - 1].year;
    } else {
        const start = parseInt(val);
        const end = start + 9;
        const maxYear = allData[allData.length - 1].year; 
        
        startYear.value = start;
        endYear.value = end > maxYear ? maxYear : end;
    }
    updateDashboard();
  });

  startYear.addEventListener("change", () => {
    if (parseInt(startYear.value) > parseInt(endYear.value)) {
        endYear.value = startYear.value;
    }
    decadeFilter.value = "all"; 
    updateDashboard();
  });

  endYear.addEventListener("change", () => {
     if (parseInt(endYear.value) < parseInt(startYear.value)) {
        startYear.value = endYear.value;
    }
    decadeFilter.value = "all";
    updateDashboard();
  });

  resetBtn.addEventListener("click", () => {
    decadeFilter.value = "all";
    startYear.value = allData[0].year;
    endYear.value = allData[allData.length - 1].year;
    updateDashboard();
  });
}

function updateDashboard() {
    const start = parseInt(document.getElementById("start-year").value);
    const end = parseInt(document.getElementById("end-year").value);

    // Filter data
    const filteredFullData = allData.filter(d => d.year >= start && d.year <= end);
    
    // Calculate new stats
    const metrics = calculateMetrics(filteredFullData);
    updateMetricsUI(metrics);
    renderCharts(filteredFullData);
}

function calculateMetrics(data) {
    if (data.length === 0) return { avg: 0, max: { value: 0, year: '-' }, min: { value: 0, year: '-' }, volatility: 0 };

    const inflations = data.map(d => d.inflation);
    const avg = inflations.reduce((a, b) => a + b, 0) / inflations.length;
    
    // Find Max/Min objects
    let maxVal = -Infinity;
    let maxYear = '-';
    let minVal = Infinity;
    let minYear = '-';

    data.forEach(d => {
        if (d.inflation > maxVal) { maxVal = d.inflation; maxYear = d.year; }
        if (d.inflation < minVal) { minVal = d.inflation; minYear = d.year; }
    });

    // Volatility (SD)
    const squareDiffs = inflations.map(value => {
        const diff = value - avg;
        return diff * diff;
    });
    const avgSquareDiff = squareDiffs.reduce((a, b) => a + b, 0) / squareDiffs.length;
    const volatility = Math.sqrt(avgSquareDiff);

    return {
        avg: avg,
        max: { value: maxVal, year: maxYear },
        min: { value: minVal, year: minYear },
        volatility: volatility
    };
}

function updateMetricsUI(metrics) {
    document.getElementById("avg-inflation").innerText = `${metrics.avg.toFixed(1)}%`;
    
    // Update label text and values
    const maxCard = document.getElementById("max-inflation").parentElement;
    maxCard.querySelector(".label").innerText = `Peak (${metrics.max.year})`;
    document.getElementById("max-inflation").innerText = `${metrics.max.value.toFixed(1)}%`;

    const minCard = document.getElementById("min-inflation").parentElement;
    minCard.querySelector(".label").innerText = `Low (${metrics.min.year})`;
    document.getElementById("min-inflation").innerText = `${metrics.min.value.toFixed(1)}%`;

    document.getElementById("volatility").innerText = `${metrics.volatility.toFixed(1)}%`;
}

function renderCharts(data) {
  const years = data.map((d) => d.year);
  const inflation = data.map((d) => d.inflation);

  // 1. Main Trend Chart
  const mainCtx = document.getElementById("mainTrendChart").getContext("2d");
  if (chartInstances.main) chartInstances.main.destroy();
  
  chartInstances.main = new Chart(mainCtx, {
    type: "line",
    data: {
      labels: years,
      datasets: [
        {
          label: "Inflation Rate (%)",
          data: inflation,
          borderColor: "#00d2ff",
          backgroundColor: "rgba(0, 210, 255, 0.1)",
          borderWidth: 3,
          fill: true,
          tension: 0.4,
          pointRadius: 0,
          pointHoverRadius: 6,
          pointHoverBackgroundColor: "#fff",
          pointHoverBorderColor: "#00d2ff",
          pointHoverBorderWidth: 3,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          mode: "index",
          intersect: false,
          backgroundColor: "rgba(5, 7, 10, 0.9)",
          titleColor: "#fff",
          bodyColor: "#fff",
          borderColor: "rgba(255, 255, 255, 0.1)",
          borderWidth: 1,
          padding: 12,
          displayColors: false,
          callbacks: {
            label: (context) => `Inflation: ${context.raw.toFixed(2)}%`,
          },
        },
      },
      scales: {
        x: {
          grid: { display: false },
          ticks: { color: "#a0aec0", maxRotation: 0 },
        },
        y: {
          grid: { color: "rgba(255, 255, 255, 0.05)" },
          ticks: { color: "#a0aec0" },
        },
      },
    },
  });

  // 2. Decade Chart
  const decadeGroups = {};
  data.forEach(d => {
      const dec = Math.floor(d.year / 10) * 10;
      if (!decadeGroups[dec]) decadeGroups[dec] = [];
      decadeGroups[dec].push(d.inflation);
  });

  const decLabels = Object.keys(decadeGroups).sort();
  const decValues = decLabels.map(dec => {
      const arr = decadeGroups[dec];
      return arr.reduce((a,b)=>a+b,0) / arr.length;
  });

  const decadeCtx = document.getElementById("decadeChart").getContext("2d");
  if (chartInstances.decade) chartInstances.decade.destroy();

  chartInstances.decade = new Chart(decadeCtx, {
    type: "bar",
    data: {
      labels: decLabels.map((d) => `${d}s`),
      datasets: [
        {
          data: decValues,
          backgroundColor: [
            "rgba(43, 147, 72, 0.6)",
            "rgba(0, 210, 255, 0.6)",
            "rgba(58, 123, 213, 0.6)",
            "rgba(255, 75, 43, 0.6)",
            "rgba(0, 210, 255, 0.6)",
            "rgba(58, 123, 213, 0.6)",
          ],
          borderRadius: 8,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        x: { grid: { display: false }, ticks: { color: "#a0aec0" } },
        y: {
          grid: { color: "rgba(255, 255, 255, 0.05)" },
          ticks: { color: "#a0aec0" },
        },
      },
    },
  });

  // 3. Changes Chart
  const changeCtx = document.getElementById("changeChart").getContext("2d");
  if (chartInstances.change) chartInstances.change.destroy();

  chartInstances.change = new Chart(changeCtx, {
    type: "bar",
    data: {
      labels: years,
      datasets: [
        {
          label: "YoY Change",
          data: data.map((d) => d.change || 0),
          backgroundColor: data.map((d) =>
            (d.change || 0) >= 0
              ? "rgba(255, 75, 43, 0.6)"
              : "rgba(43, 147, 72, 0.6)"
          ),
          borderRadius: 4,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        x: { grid: { display: false }, ticks: { color: "#a0aec0" } },
        y: {
          grid: { color: "rgba(255, 255, 255, 0.05)" },
          ticks: { color: "#a0aec0" },
        },
      },
    },
  });
}
