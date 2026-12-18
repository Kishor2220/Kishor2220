-- Return one delivered item that has no matching return case.
-- Items in the same order have different item IDs.
SELECT i.order_id, i.item_id, i.pickup, i.inspection, i.repair,
       i.pickup + i.inspection + i.repair AS handling_cost
FROM order_items AS i
WHERE i.status = 'delivered'
  AND NOT EXISTS (
      SELECT 1
      FROM return_cases AS r
      WHERE r.order_id = i.order_id AND r.item_id = i.item_id
  )
ORDER BY i.order_id, i.item_id
LIMIT 1;
