CHECK FUNCTION add_item
    PARAM quantity TYPE int
END
CHECK FUNCTION apply_discount
    PARAM percentage TYPE float
    RETURN TYPE float
END
CHECK FUNCTION calculate_tax
    PARAM tax_rate TYPE float
    RETURN TYPE float
END
CHECK FUNCTION calculate_bulk_price
    PARAM discount TYPE float
    RETURN TYPE float
END
CHECK CALL calculate_tax
    ARG 1 TYPE float
END
CHECK CALL add_item
    ARG 2 TYPE int
END
CHECK CALL process_order
    ARG 2 TYPE float
END
CHECK CALL Product
    ARG 3 TYPE float
END