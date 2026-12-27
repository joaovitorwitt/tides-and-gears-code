"""Every computed number in video 10 (Knight Capital, 1 August 2012). Run: python knight.py
Two parts:
1. A toy order router with the logic the SEC order describes (paragraphs 13-16): a parent order is filled by
   sending child orders, and a counter of filled shares tells the loop when to stop. In 2005 the counter was
   moved to an earlier point in the code, so the old "Power Peg" loop no longer saw it. In 2012 a flag that
   used to switch Power Peg on was reused for new code, and one of eight servers missed the new code.
   This is my code, not Knight's: only the logic is from the order. Order sizes and speeds here are invented.
2. Arithmetic on the order's own numbers (paragraphs 1, 17, 19, 23), with an even rate over the 45 minutes.
   The order doesn't say how the rate changed inside those minutes, so the averages are only averages."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

# --- 1. the toy router -------------------------------------------------------------------------------------
def power_peg(qty, child, max_children, counter_in_loop, output_check=False):
    """Send child orders of `child` shares until the parent's `qty` shares are filled.
    counter_in_loop=True is the old code: each fill is added to the count, and the loop stops when it's full.
    counter_in_loop=False is the code after the 2005 move: the count is taken once, before the loop,
    so the loop never sees the fills. Every child order fills in full here (a toy)."""
    filled_seen, filled, sent = 0, 0, 0
    while sent < max_children:
        if filled_seen >= qty: break                    # the stop rule: the parent is full
        if output_check and (sent+1)*child > qty: break # a check outside the loop: never send more than came in
        sent += 1; filled += child                      # a child order goes out and comes back filled
        if counter_in_loop: filled_seen += child        # 2003: the count is updated here; 2005: it isn't
    return sent, filled

def server(flag, has_new_code, qty, child, max_children):
    """What one server does with an order. The flag used to mean Power Peg; in 2012 it meant the new code."""
    if not flag: return 0, 0                            # an ordinary order, handled elsewhere
    if has_new_code: return -(-qty // child), qty       # new code: fills the order and stops (toy)
    return power_peg(qty, child, max_children, counter_in_loop=False)   # old code, broken counter

def toy():
    qty, child, budget = 500, 100, 10_000               # an invented order of 500 shares, 100 a child order
    old = power_peg(qty, child, budget, True); moved = power_peg(qty, child, budget, False)
    checked = power_peg(qty, child, budget, False, output_check=True)
    servers = [server(True, s < 7, qty, child, budget) for s in range(8)]     # 7 got the new code, 1 didn't
    after = [server(True, False, qty, child, budget) for s in range(8)]       # new code removed from all
    return {"order_shares": qty, "child_shares": child, "child_order_budget": budget,
            "power_peg_2003_children": old[0], "power_peg_2003_filled": old[1],
            "power_peg_after_2005_children": moved[0], "power_peg_after_2005_filled": moved[1],
            "stopped_only_by_budget": moved[0] == budget,
            "with_output_check_children": checked[0], "with_output_check_filled": checked[1],
            "eight_servers_children": [s[0] for s in servers],
            "after_uninstall_children": [s[0] for s in after],
            "runaway_servers_before": sum(s[0] == budget for s in servers),
            "runaway_servers_after": sum(s[0] == budget for s in after)}

# --- 2. the order's own numbers ----------------------------------------------------------------------------
SEC = {"parent_orders": 212, "executions": 4_000_000, "shares": 397_000_000, "stocks": 154, "minutes": 45,
       "long_usd": 3.5e9, "long_stocks": 80, "short_usd": 3.15e9, "short_stocks": 74, "loss_usd": 460e6,
       "account_33_limit_usd": 2e6, "bnet_emails": 97, "first_email": "8:01", "open": "9:30",
       "servers": 8, "power_peg_last_used": 2003, "counter_moved": 2005, "penalty_usd": 12e6}

def arithmetic():
    s = SEC["minutes"]*60; gross = SEC["long_usd"]+SEC["short_usd"]
    first, op = [int(x) for x in SEC["first_email"].split(":")], [int(x) for x in SEC["open"].split(":")]
    r = {"executions_per_second": round(SEC["executions"]/s),
         "executions_per_minute": round(SEC["executions"]/SEC["minutes"]),
         "shares_per_execution": round(SEC["shares"]/SEC["executions"], 1),
         "executions_per_parent_order": round(SEC["executions"]/SEC["parent_orders"]),
         "shares_per_parent_order": round(SEC["shares"]/SEC["parent_orders"]),
         "gross_position_usd": gross,
         "gross_per_minute_usd": round(gross/SEC["minutes"]),
         "gross_per_second_usd": round(gross/s),
         "loss_per_minute_usd": round(SEC["loss_usd"]/SEC["minutes"]),
         "seconds_to_33_account_limit": round(SEC["account_33_limit_usd"]/(gross/s), 2),
         "gross_over_33_account_limit": round(gross/SEC["account_33_limit_usd"]),
         "minutes_of_emails_before_open": (op[0]-first[0])*60+op[1]-first[1],
         "years_power_peg_unused": 2012-SEC["power_peg_last_used"],
         "years_since_counter_moved": 2012-SEC["counter_moved"],
         "penalty_share_of_loss": round(SEC["penalty_usd"]/SEC["loss_usd"], 3)}
    # if a firm-wide cap had stopped orders automatically: how long until each cap, at the average rate
    r["seconds_to_cap_at_average_rate"] = {f"{c/1e6:g} million": round(c/(gross/s), 1) for c in (10e6, 100e6, 1e9)}
    return r

if __name__ == "__main__":
    out = {"toy_router": toy(), "sec_numbers": SEC, "arithmetic": arithmetic()}
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
