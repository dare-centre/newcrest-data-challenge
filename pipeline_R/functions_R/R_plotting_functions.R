# Model visualisation utilities for the DARE-Newcrest flotation plant data
# challenge.
#
# Provides functions for plotting observed versus modelled values and applying
# a custom plotting theme.

library(ggplot2)

###############################################################################
###############################################################################

plot_model_fit <- function(x, y_obs, y_mod, mod_metrics = NULL, title = "") {

  # Visualise model predictions against observed values.
  #
  # Generate a scatter plot showing observed versus modelled values, including
  # a 1:1 reference line.

  ggplot(data.frame("y_obs" = y_obs, "y_mod" = y_mod),
         aes(x = y_obs, y = y_mod)) +
    geom_point(shape = 16) +   # Medium size, filled round point.
    geom_abline(slope = 1) +
    xlab("Observed") +
    ylab("Modelled") +
    theme_dare()
}

###############################################################################
###############################################################################

theme_dare <- function() {

  # Ensure required fonts are available.
  extrafont::loadfonts(quiet = TRUE)

  theme(axis.line = element_line(linewidth = 0.4),
        axis.text = element_text(colour = "black"),
        axis.ticks = element_line(colour = "black"),
        legend.position = "none",
        panel.background = element_rect(fill = "white"),
        panel.border = element_rect(
          colour = "black",
          fill = "transparent"
        ),
        panel.grid.major = element_line(
          colour = "grey",
          linetype = "dashed",
          linewidth = 0.25
        ),
        panel.grid.minor = element_line(
          colour = "grey",
          linetype = "dashed",
          linewidth = 0.25
        ),
        text = element_text(family = "CM Roman", size = 10))
}

###############################################################################
###############################################################################
