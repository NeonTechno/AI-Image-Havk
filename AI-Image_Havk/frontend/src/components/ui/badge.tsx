import * as React from "react"
import { cn } from "@/lib/utils"

const badgeVariants = {
  default: "inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold",
  secondary: "border-transparent bg-secondary text-secondary-foreground hover:bg-secondary/80",
  destructive:
    "border-transparent bg-destructive text-destructive-foreground hover:bg-destructive/80",
  outline: "border text-foreground",
} as const

interface BadgeProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: keyof typeof badgeVariants
}

export function Badge(
  { className, variant = "default", ...props }: BadgeProps
) {
  return (
    <button
      className={cn(
        badgeVariants.default,
        badgeVariants[variant],
        className
      )}
      {...props}
    />
  )
}
Badge.displayName = "Badge"