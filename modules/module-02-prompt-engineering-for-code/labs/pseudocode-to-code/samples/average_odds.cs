using System;

public static class Program
{
    public static void Main()
    {
        int[] numbers = { 5, 2, 9, 1, 7, 4 };
        int total = 0;
        int count = 0;

        for (int idx = 0; idx < numbers.Length; idx++)
        {
            int value = numbers[idx];
            if (value % 2 == 1)
            {
                total += value;
                count += 1;
            }
        }

        if (count == 0)
        {
            Console.WriteLine("No odd numbers.");
        }
        else
        {
            double average = (double)total / count;
            Console.WriteLine("Average odd number:");
            Console.WriteLine(average);
        }
    }
}
