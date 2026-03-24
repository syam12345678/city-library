async def get_summary(conn):
    rows = await conn.fetch("""
        SELECT 
            m.mr_code,
            m.mr_name,
            COUNT(v.visit_id) AS total_visits,
            COALESCE(SUM(v.pob_amount), 0) AS total_pob,
            ROUND(AVG(v.pob_amount), 2) AS avg_pob
        FROM medical_reps m
        LEFT JOIN dcr_visits v ON v.mr_code = m.mr_code
        GROUP BY m.mr_code, m.mr_name
        ORDER BY total_pob DESC
    """)
    
    return [dict(r) for r in rows]


async def get_monthly_achievement(conn, year: int, month: int):
    rows = await conn.fetch("""
        SELECT 
            m.mr_code,
            m.mr_name,
            m.region,
            COUNT(v.visit_id) AS actual_visits,
            COUNT(DISTINCT v.doctor_code) AS unique_doctors,
            COALESCE(SUM(v.pob_amount), 0) AS total_pob,
            ROUND(COUNT(v.visit_id) * 100.0 / 60, 1) AS achievement_pct
        FROM medical_reps m
        LEFT JOIN dcr_visits v
            ON v.mr_code = m.mr_code
            AND EXTRACT(YEAR FROM v.visit_date) = $1
            AND EXTRACT(MONTH FROM v.visit_date) = $2
        GROUP BY m.mr_code, m.mr_name, m.region
        ORDER BY achievement_pct DESC
    """, year, month)

    result = []

    for row in rows:
        data = dict(row)
        pct = float(data["achievement_pct"])

        if pct >= 80:
            data["status"] = "On Track"
        elif pct >= 50:
            data["status"] = "At Risk"
        else:
            data["status"] = "Critical"

        result.append(data)

    return result

async def get_all_reports(conn):
    rows = await conn.fetch(
        "SELECT * FROM medical_reps ORDER BY mr_code ASC"
    )
    return [dict(r) for r in rows]