import { useState, useEffect, useRef } from 'react'

function easeOutQuart(t) {
  return 1 - Math.pow(1 - t, 4)
}

export default function useCountUp(targets, duration = 1300, delay = 400, started = false, onComplete) {
  const [values, setValues] = useState(() => targets.map(() => 0))
  const rafRef = useRef(null)
  const startTimeRef = useRef(null)
  const calledCompleteRef = useRef(false)

  useEffect(() => {
    if (!started) return

    calledCompleteRef.current = false
    setValues(targets.map(() => 0))

    const timeoutId = setTimeout(() => {
      startTimeRef.current = null

      function tick(timestamp) {
        if (startTimeRef.current === null) {
          startTimeRef.current = timestamp
        }

        const elapsed = timestamp - startTimeRef.current
        const rawProgress = elapsed / duration
        const progress = Math.min(rawProgress, 1)
        const eased = easeOutQuart(progress)

        setValues(targets.map((v) => v * eased))

        if (progress < 1) {
          rafRef.current = requestAnimationFrame(tick)
        } else {
          setValues(targets.map((v) => v))
          if (!calledCompleteRef.current) {
            calledCompleteRef.current = true
            if (typeof onComplete === 'function') {
              onComplete()
            }
          }
        }
      }

      rafRef.current = requestAnimationFrame(tick)
    }, delay)

    return () => {
      clearTimeout(timeoutId)
      if (rafRef.current !== null) {
        cancelAnimationFrame(rafRef.current)
      }
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [started])

  return values
}
