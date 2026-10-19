const order = [];
setTimeout(() => order.push('timeout'), 0);
Promise.resolve().then(() => order.push('micro'));
process.nextTick(() => order.push('tick'));
order.push('sync');
setTimeout(() => {
  if (order.join() !== 'sync,tick,micro,timeout') { console.error(order); process.exit(1); }
  console.log('OK');
}, 5);
