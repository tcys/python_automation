def check_wireless_kpi(throughput_mbps, bler):
    """
    Check whether wireless KPIs meet the requirements.
    """
    throughput_pass = throughput_mbps >= 100
    bler_pass = bler <= 0.10

    return throughput_pass and bler_pass