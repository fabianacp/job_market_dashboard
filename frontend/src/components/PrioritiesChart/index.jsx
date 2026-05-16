import { useState, useEffect } from 'react'
import createPlotlyComponent from 'react-plotly.js/factory'
import Plotly from 'plotly.js-cartesian-dist-min'
import { CHART_DATA, X_RANGE, Y_RANGE, Y_TICK_VALS, SOURCES } from '../../data/chartData.js'
import useCountUp from './useCountUp.js'
import {
  hexToRgba,
  buildValueAnnotations,
  buildShapes,
  buildGroupLabels,
} from './annotations.js'
import styles from './styles.module.css'

const Plot = createPlotlyComponent(Plotly)

const FONT_FAMILY = "'Inter', 'Helvetica Neue', Arial, sans-serif"

export default function PrioritiesChart() {
  const [hoveredIndex, setHoveredIndex] = useState(null)
  const [isVisible, setIsVisible] = useState(false)

  const targets = CHART_DATA.map((d) => d.value)
  const animatedValues = useCountUp(targets, 1300, 400, isVisible)

  useEffect(() => {
    function handleMessage(e) {
      if (e.data === 'start') {
        setIsVisible(true)
      }
    }
    window.addEventListener('message', handleMessage)
    return () => {
      window.removeEventListener('message', handleMessage)
    }
  }, [])

  const traces = CHART_DATA.map((d, i) => ({
    type: 'bar',
    name: d.category,
    x: [d.xPos],
    y: [animatedValues[i]],
    marker: {
      color:
        hoveredIndex !== null && hoveredIndex !== i
          ? hexToRgba(d.color, 0.35)
          : d.color,
      line: {
        width: 0,
      },
      cornerradius: 4,
    },
    width: 0.8,
    showlegend: false,
    hovertemplate: `<b>${d.category}</b><br>${d.displayValue}<extra></extra>`,
    hoverlabel: {
      bgcolor: '#1A1A1A',
      font: {
        color: '#ffffff',
        size: 13,
        family: FONT_FAMILY,
      },
      bordercolor: '#1A1A1A',
    },
  }))

  const valueAnnotations = buildValueAnnotations(CHART_DATA, animatedValues)
  const groupLabels = buildGroupLabels(X_RANGE)

  const annotations = [
    ...valueAnnotations,
    ...groupLabels,
  ]

  const layout = {
    xaxis: {
      tickvals: CHART_DATA.map((d) => d.xPos),
      ticktext: CHART_DATA.map(() => ''),
      showticklabels: false,
      ticks: '',
      showgrid: false,
      zeroline: false,
      showline: false,
      range: X_RANGE,
    },
    yaxis: {
      tickvals: Y_TICK_VALS,
      ticktext: ['', '$20B', '$40B', '$60B', '$80B', '$100B', '$120B'],
      tickfont: {
        family: FONT_FAMILY,
        size: 11,
        color: '#BBBBBB',
      },
      showgrid: true,
      gridcolor: '#F0F0F0',
      gridwidth: 1,
      zeroline: true,
      zerolinecolor: '#E8E8E8',
      zerolinewidth: 1,
      showline: false,
      range: Y_RANGE,
    },
    shapes: buildShapes(CHART_DATA),
    annotations,
    plot_bgcolor: '#FFFFFF',
    paper_bgcolor: '#FFFFFF',
    margin: {
      l: 55,
      r: 25,
      t: 75,
      b: 24,
    },
    font: {
      family: FONT_FAMILY,
    },
    showlegend: false,
    hovermode: 'closest',
  }

  const config = {
    displayModeBar: false,
    responsive: true,
  }

  function handleHover(event) {
    if (event.points && event.points.length > 0) {
      setHoveredIndex(event.points[0].curveNumber)
    }
  }

  function handleUnhover() {
    setHoveredIndex(null)
  }

  return (
    <div
      className={styles.wrapper}
      role="img"
      aria-label="Bar chart comparing US investment: Private Sector AI $109B, Defense AI $13.4B, Civilian AI Research $3.3B, Federal Childcare $21B"
    >
      <header className={styles.header}>
        <h1 className={styles.title}>A Nation's Priorities — By The Numbers</h1>
        <p className={styles.subtitle}>
          How the United States allocates capital across artificial intelligence and human welfare
        </p>
      </header>
      <div className={styles.chartContainer}>
        <Plot
          data={traces}
          layout={layout}
          config={config}
          style={{ width: '100%', height: '100%' }}
          onHover={handleHover}
          onUnhover={handleUnhover}
          useResizeHandler
        />
      </div>
      <div className={styles.legend}>
        {CHART_DATA.map((d) => (
          <div key={d.id} className={styles.legendItem}>
            <div className={styles.legendSwatch} style={{ backgroundColor: d.color }} />
            <div className={styles.legendText}>
              <span className={styles.legendLabel}>{d.category}</span>
              <span className={styles.legendSub}>{d.subtitleLine1}</span>
              <span className={styles.legendSub}>{d.subtitleLine2}</span>
            </div>
          </div>
        ))}
      </div>
      <footer className={styles.footer}>
        <p className={styles.statement}>
          These are not accounting figures. They are a statement of values.
        </p>
        <p className={styles.sources}>Sources: {SOURCES.join(' · ')}</p>
      </footer>
    </div>
  )
}
