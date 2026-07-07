/**
 * DATA STRUCTURES: 
 * Arrays : Traverse structure in order, access specific indexes, compare elements from both ends. Sliding window, prefix sum, etc.
 * String : concatenation could go 0(n2) easly, most languages is, instead use char arrays and join at the end or StringBuilders.
 *           Find longest substring without repeating characters, check if two string are anagrams, return all subrtrins that match patterns.
 *          Never use brute force character check. Use slide windows or any other
 * Set: use in sliding windows when a window is unique, track if something exists
 * 
 * BIG O:
 * O(1): Access array index or Set
 * O(log n): Divide the proble in half each time (Binary search)
 * O(n): Traversing array
 * O(n log n): Sorting.  Input up to 10^5
 * O (n2): nested loops. Input up to 10^4
 * 
 * 
 * Two Pointer: Same direction (track range, fast and slow pointer, detect patterns. ), opposite ends (palindromes, ordered)
 * 
 */

function frequencyMap(data : string[])  : void {
    let frequency : Record<string, number> = {};
    for (let item in data) {
        if (frequency[item]) {
            frequency[item] += 1;
        } else {
            frequency[item] = 1;
        }
    }
}

/**
 * Store all numbers with their index
 * Loop throu list of numbers
 * For each number, check differenc with target
 * Check if difference is in the number-index map
 */
function twoSum(nums: number[], target: number) : number[] {
    if (!nums) {
        return [];
    }

    let numIndexMap : Record<number, number> = {};
    //console.log("MAP: ", numIndexMap);
    for (let i = 0; i < nums.length; i++) {
        const num = nums[i];
        if (num === undefined || num === null) {
            continue;
        }
        //console.log("NUM : ", num);
        const difference : number = target - num;
        //console.log("DIFF", difference);
        if (
            numIndexMap[difference] !== null 
            && numIndexMap[difference] !== undefined
            && numIndexMap[difference] !== i
        ) {
            return [i, numIndexMap[difference]];
        } 
        
        numIndexMap[num] = i;

    }

    return [];
}

//console.log("Result: ", twoSum([3, 3], 6));


//Two Pointer: Palindromes, reversals, merging sorted data, K sized comparisions
function isPalindrome(s: string) : boolean {

    if (s.replace(/[^a-z0-9]/ig, "") === ""){
        return true;
    }

    let start = 0;
    let end = s.length - 1;
    while (start < end) {
        while (!s.charAt(start).match(/[a-z0-0]/i)) {
            start++;
        }
        while (!s.charAt(end).match(/[a-z0-9]/i)) {
            end--;
        }
        console.log(`Comparing ${s.charAt(start).toLowerCase()} == ${s.charAt(end).toLowerCase()}`);
        if (s.charAt(start).toLowerCase() !== s.charAt(end).toLowerCase()) {
            return false;
        }
        start++;
        end--;
    } 
    return true;
}

//console.log("Is Palindrome: ", isPalindrome(".,"));

 class ListNode {
      val: number
      next: ListNode | null
      constructor(val?: number, next?: ListNode | null) {
          this.val = (val===undefined ? 0 : val)
          this.next = (next===undefined ? null : next)
      }
}

function middleNode(head: ListNode | null): ListNode | null {
    let slowPointer = head;
    let fastPointer = head;
    while (fastPointer && fastPointer.next) {
        slowPointer = slowPointer?.next;
        fastPointer = fastPointer?.next.next;
    }

    return slowPointer;
}

function removeDuplicates(nums: number[]): number[] {
    let left = 0;
    let right = 1;
    while (left < right && nums[left] !== undefined && nums[right] !== undefined) {
        console.log("Left: ", nums[left]);
            console.log("Right: ", nums[right]);
        while (nums[left] === nums[right]) {
            right++;
        }
        nums[left + 1] = nums[right];
        left++;
        
    }

    return nums;
};

//console.log("NEW ARRAY: ", removeDuplicates([0,0,1,1,1,2,2,3,3,4]));


/**
 * Sliding window
 * Fixed:
 * Find maximum average of any subarray of size k
 * Return sum of every k length block
 * Find subarray of length K with the largest/smallest N
 * Dynamic:
 */
