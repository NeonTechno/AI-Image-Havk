import * as React from "react"

import { Upload } from "lucide-react"

export function DragDrop(
  props: React.SVGProps<SVGSVGElement> & { className?: string }
) {
  return (
    <svg
      {...props}
      className="h-4 w-4"
      fill="none"
      viewBox="0 0 24 24"
      stroke="currentColor"
    >
      <path
        strokeLinecap="round"
        strokeLinejoin="round"
        strokeWidth="2"
        d="M3 16l5-5m0 0l5 5m-5-5v12m-3-4h12"
      />
    </svg>
  )
}