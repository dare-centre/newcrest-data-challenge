# Data-loading utilities for the DARE-Newcrest flotation plant data challenge.
#
# Provides functions for loading raw process data and preprocessed hourly
# training and test datasets.

###############################################################################
###############################################################################

load_raw_data <- function() {

  # Build data path.
  target_filepath <- here::here(
    "data", "raw_data",
    "MiningProcess_Flotation_Plant_Database.csv"
  )

  # Attempt data import.
  df <- tryCatch({
    # Handle missing files.
    if (!file.exists(target_filepath)) {
      cat("Error. Missing file: ", target_filepath, ".", sep = "")
      return(data.frame())
    }

    # Handle accessible, but empty files.
    if (file.info(target_filepath)$size == 0) {
      cat("Warning. Empty file: ", target_filepath, ".", sep = "")
      return(data.frame())
    }

    # Get data.
    # N.B. Assumes a header row is present.
    suppressMessages(
      as.data.frame(readr::read_csv(
        file = target_filepath,
        locale = readr::locale(decimal_mark = ","),
        show_col_types = FALSE
      ))
    )

  }, error = function(e) {
    cat("Error. File: ", target_filepath, ". Message: ", e$message, sep = "")
    data.frame()
  })
}

###############################################################################
###############################################################################

load_hourly_data <- function() {

  # Load the hourly data

  train_data <- readr::read_csv(
    file = here::here(
      "data",
      "hourly_train_data.csv"
    ),
    show_col_types = FALSE
  )
  test_data <- readr::read_csv(
    file = here::here(
      "data",
      "hourly_test_data.csv"
    ),
    show_col_types = FALSE
  )

  train_x <- train_data[, !(names(train_data) %in% "% Silica Concentrate")]
  train_y <- train_data[, "% Silica Concentrate"]
  test_x <- test_data[, !(names(test_data) %in% "% Silica Concentrate")]
  test_y <- test_data[, "% Silica Concentrate"]

  list("train_x" = train_x, "train_y" = train_y,
       "test_x" = test_x, "test_y" = test_y)
}

###############################################################################
###############################################################################
