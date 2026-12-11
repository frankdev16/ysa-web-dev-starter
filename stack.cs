using System;
using System.Linq;
using System.Collections.Generic;
using System.Diagnostics;

public class Program
{
    public static void Main(string[] args)
    
    {
        Stack<string> stack = new Stack<string>();

        stack.Push("merlin");
        stack.Push("LOTR");
        stack.Push("Harry Potter");
        stack.Push("GOT");
        stack.Push("Hobbits");

        var myindex = stack.ToList().IndexOf("LOTR");

        Console.WriteLine(myindex);

    }
}