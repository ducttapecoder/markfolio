# Plot the decay measurements and write the figure as a PNG.
#
# Usage: Rscript analysis/decay.R data/decay.csv .markfolio/figure-staging/decay-r.png
#
# Needs R with ggplot2 (for example install.packages("ggplot2")); MarkFolio
# installs neither. The figure is written to the path given, in one save, before
# the program exits: what a Managed Rebuild expects of its task.

args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 2) stop("usage: decay.R <data.csv> <out.png>")

suppressPackageStartupMessages(library(ggplot2))

measurements <- read.csv(args[[1]])
plot <- ggplot(measurements, aes(x = time_s, y = activity)) +
  geom_line(colour = "#cf222e") +
  geom_point(colour = "#cf222e") +
  labs(x = "Time (s)", y = "Activity (counts/s)", title = "Decay (R, ggplot2)") +
  theme_minimal()

# The staging folder is git-ignored, so a fresh copy has none until a rebuild makes it.
dir.create(dirname(args[[2]]), recursive = TRUE, showWarnings = FALSE)
ggsave(args[[2]], plot, device = "png", width = 6.4, height = 4, dpi = 100)
