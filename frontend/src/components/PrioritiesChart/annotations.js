const FONT = "'Inter', 'Helvetica Neue', Arial, sans-serif"

export function hexToRgba(hex, alpha) {
  const cleaned = hex.replace('#', '')
  const r = parseInt(cleaned.substring(0, 2), 16)
  const g = parseInt(cleaned.substring(2, 4), 16)
  const b = parseInt(cleaned.substring(4, 6), 16)
  return `rgba(${r},${g},${b},${alpha})`
}

function formatAnimatedValue(value) {
  if (value >= 100) {
    return `$${Math.round(value)}B`
  } else if (value >= 10) {
    return `$${value.toFixed(1)}B`
  } else {
    return `$${value.toFixed(1)}B`
  }
}

export function buildValueAnnotations(data, animatedValues) {
  return data.map((d, i) => {
    const animVal = animatedValues[i]
    const text = `<b>${formatAnimatedValue(animVal)}</b>`
    return {
      x: d.xPos,
      y: animVal,
      xref: 'x',
      yref: 'y',
      text,
      showarrow: false,
      font: {
        family: FONT,
        size: 15,
        color: '#555555',
      },
      xanchor: 'center',
      yanchor: 'bottom',
      yshift: 8,
    }
  })
}

export function buildSubtitleAnnotations(data, xRange) {
  const annotations = []
  const rangeWidth = xRange[1] - xRange[0]

  data.forEach((d) => {
    const paperX = (d.xPos - xRange[0]) / rangeWidth

    annotations.push({
      x: paperX,
      y: -0.18,
      xref: 'paper',
      yref: 'paper',
      text: d.subtitleLine1,
      showarrow: false,
      font: {
        family: FONT,
        size: 9,
        color: '#888888',
      },
      align: 'center',
      xanchor: 'center',
      yanchor: 'top',
    })

    annotations.push({
      x: paperX,
      y: -0.25,
      xref: 'paper',
      yref: 'paper',
      text: d.subtitleLine2,
      showarrow: false,
      font: {
        family: FONT,
        size: 9,
        color: '#888888',
      },
      align: 'center',
      xanchor: 'center',
      yanchor: 'top',
    })
  })

  return annotations
}

export function buildComparisonAnnotations(data) {
  const privateAi = data.find((d) => d.id === 'private-ai')
  const civilianAi = data.find((d) => d.id === 'civilian-ai')

  return [
    {
      x: privateAi.xPos,
      y: privateAi.value,
      xref: 'x',
      yref: 'y',
      ax: 120,
      ay: -30,
      axref: 'pixel',
      ayref: 'pixel',
      text: '<b>5×</b> the federal<br>childcare budget',
      showarrow: true,
      arrowhead: 2,
      arrowsize: 0.9,
      arrowwidth: 1.5,
      arrowcolor: '#CCCCCC',
      font: {
        family: FONT,
        size: 12,
        color: '#444444',
      },
      bgcolor: 'rgba(255,255,255,0.95)',
      borderpad: 6,
      xanchor: 'left',
      yanchor: 'middle',
    },
    {
      x: civilianAi.xPos,
      y: civilianAi.value + 2,
      xref: 'x',
      yref: 'y',
      ax: -90,
      ay: -45,
      axref: 'pixel',
      ayref: 'pixel',
      text: 'Just <b>3%</b> of<br>private AI investment',
      showarrow: true,
      arrowhead: 2,
      arrowsize: 0.9,
      arrowwidth: 1.5,
      arrowcolor: '#CCCCCC',
      font: {
        family: FONT,
        size: 12,
        color: '#444444',
      },
      bgcolor: 'rgba(255,255,255,0.95)',
      borderpad: 6,
      xanchor: 'right',
      yanchor: 'middle',
    },
  ]
}

export function buildShapes() {
  return []
}

export function buildSectorLabels(xRange) {
  const rangeWidth = xRange[1] - xRange[0]

  const privatePaperX = (1.0 - xRange[0]) / rangeWidth
  const governmentPaperX = (2.8 - xRange[0]) / rangeWidth

  return [
    {
      x: privatePaperX,
      y: -0.11,
      xref: 'paper',
      yref: 'paper',
      text: 'Private Sector',
      showarrow: false,
      font: {
        family: FONT,
        size: 11,
        color: '#C0C0C0',
        style: 'italic',
      },
      align: 'center',
      xanchor: 'center',
      yanchor: 'top',
    },
    {
      x: governmentPaperX,
      y: -0.11,
      xref: 'paper',
      yref: 'paper',
      text: 'Government',
      showarrow: false,
      font: {
        family: FONT,
        size: 11,
        color: '#C0C0C0',
        style: 'italic',
      },
      align: 'center',
      xanchor: 'center',
      yanchor: 'top',
    },
  ]
}

export function buildGroupLabels(xRange) {
  const rangeWidth = xRange[1] - xRange[0]
  const aiCenterPaperX = ((1.0 + 3.4) / 2 - xRange[0]) / rangeWidth
  const childcarePaperX = (7.0 - xRange[0]) / rangeWidth

  return [
    {
      x: aiCenterPaperX,
      y: 1.035,
      xref: 'paper',
      yref: 'paper',
      text: '<b>AI Spending</b>',
      showarrow: false,
      font: { family: FONT, size: 30, color: '#333333' },
      align: 'center',
      xanchor: 'center',
      yanchor: 'bottom',
    },
    {
      x: childcarePaperX,
      y: 1.035,
      xref: 'paper',
      yref: 'paper',
      text: '<b>Federal Childcare</b>',
      showarrow: false,
      font: { family: FONT, size: 30, color: '#333333' },
      align: 'center',
      xanchor: 'center',
      yanchor: 'bottom',
    },
  ]
}
