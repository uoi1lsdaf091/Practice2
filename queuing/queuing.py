def queuing_system(arrival_rate, service_rate, time):
    try:
        if arrival_rate >= service_rate:
            raise ValueError("Arrival rate must be less than service rate")
        
        rho = arrival_rate / service_rate
        avg_queue_length = rho / (1 - rho)
        avg_wait_time = 1 / (service_rate - arrival_rate)
        return {"queue_length": avg_queue_length, "wait_time": avg_wait_time}
    except Exception as e:
        raise ValueError(f"Queuing system error: {str(e)}")