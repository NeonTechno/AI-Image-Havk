import * as React from "react"
import { createPortal } from "react-dom"

interface TooltipContextProps {
  open: boolean
  setOpen: React.Dispatch<React.SetStateAction<boolean>>
  triggerRect: DOMRect | null
  setTriggerRect: React.Dispatch<React.SetStateAction<DOMRect | null>>
}

const TooltipContext = React.createContext<TooltipContextProps | null>(null)

export function TooltipProvider({
  children,
}: {
  children: React.ReactNode
}) {
  const [open, setOpen] = React.useState(false)
  const [triggerRect, setTriggerRect] = React.useState<DOMRect | null>(null)

  return (
    <TooltipContext.Provider value={{ open, setOpen, triggerRect, setTriggerRect }}>
      {children}
    </TooltipContext.Provider>
  )
}

interface TooltipProps {
  children: React.ReactNode
}

export function Tooltip({ children }: TooltipProps) {
  return <>{children}</>
}

interface TooltipTriggerProps {
  children: React.ReactNode
}

export function TooltipTrigger({ children }: TooltipTriggerProps) {
  const context = React.useContext(TooltipContext)
  if (!context) {
    throw new Error("TooltipTrigger must be used within TooltipProvider")
  }
  const { open, setOpen, triggerRect, setTriggerRect } = context

  const ref = React.useRef<HTMLElement>(null)

  React.useEffect(() => {
    const node = ref.current
    if (node) {
      setTriggerRect(node.getBoundingClientRect())
    }
  }, [])

  const handleMouseEnter = () => {
    setOpen(true)
  }

  const handleMouseLeave = () => {
    setOpen(false)
  }

  const handleFocus = () => {
    setOpen(true)
  }

  const handleBlur = () => {
    setOpen(false)
  }

  return React.cloneElement(children as React.ElementType, {
    ref,
    onMouseEnter: handleMouseEnter,
    onMouseLeave: handleMouseLeave,
    onFocus: handleFocus,
    onBlur: handleBlur,
  })
}

interface TooltipContentProps {
  children: React.ReactNode
  sideOffset?: number
}

export function TooltipContent({
  children,
  sideOffset = 4,
}: TooltipContentProps) {
  const context = React.useContext(TooltipContext)
  if (!context) {
    throw new Error("TooltipContent must be used within TooltipProvider")
  }
  const { open, triggerRect } = context

  if (!open || !triggerRect) {
    return null
  }

  // Position the tooltip above the trigger
  const top = triggerRect.top - sideOffset - 8 // 8 is the arrow height
  const left = triggerRect.left + triggerRect.width / 2

  const style = {
    position: "fixed" as const,
    top: `${top}px`,
    left: `${left}px`,
    transform: "translateX(-50%)",
    zIndex: 1000,
  }

  return createPortal(
    <div className="tooltip-content" style={style}>
      <div className="tooltip-arrow"></div>
      <div className="tooltip-inner">{children}</div>
    </div>,
    document.body
  )
}

// We'll add some basic styles for the tooltip via a style tag or CSS module.
// For simplicity, we'll inject a style tag when the component mounts.
// In a real app, you would use a CSS file.
React.useEffect(() => {
  if (document.getElementById("tooltip-styles")) {
    return
  }
  const style = document.createElement("style")
  style.id = "tooltip-styles"
  style.textContent = `
    .tooltip-content {
      background-color: #1f2937;
      color: white;
      border-radius: 4px;
      padding: 6px 8px;
      font-size: 12px;
      pointer-events: none;
      animation: fadeIn 0.1s ease-out;
    }
    .tooltip-arrow {
      position: absolute;
      top: 100%;
      left: 50%;
      transform: translateX(-50%);
      width: 0;
      height: 0;
      border-left: 4px solid transparent;
      border-right: 4px solid transparent;
      border-top: 4px solid #1f2937;
    }
    .tooltip-inner {
      max-width: 200px;
      word-wrap: break-word;
    }
    @keyframes fadeIn {
      from { opacity: 0; transform: translateX(-50%) translateY(-4px); }
      to { opacity: 1; transform: translateX(-50%) translateY(0); }
    }
  `
  document.head.appendChild(style)
  return () => {
    document.getElementById("tooltip-styles")?.remove()
  }
}, [])