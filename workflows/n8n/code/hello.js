// One item comes in, one item goes out: the message, the run number and the time
const { service, wish, run } = $input.first().json;

return [
  {
    json: {
      message: `${service} is alive. ${wish}`,
      run,
      checked_at: DateTime.utc().toISO(),
    },
  },
];
