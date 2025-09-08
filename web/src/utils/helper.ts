// Utility to format Date to 'yyyy-MM-dd'
export function formatDateToYMD(date: Date): string {
  const validDate = new Date(date);
  return validDate.toISOString().split("T")[0];
}
