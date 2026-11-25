export function quote(seats) {
  return { seats, monthlyCents: seats * (seats >= 10 ? 900 : 1200) };
}
